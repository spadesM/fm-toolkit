"""Football Manager 27 UI & Native Engine Patches (Unity Addressables bundles & game_plugin.dll).

Supports two kinds of surgical patches:
1. :class:`BytePatch` — flips a serialized UXML attribute byte inside a UI ``.bundle``
   file using :mod:`fm26save.unity_bundle` (only the affected LZ4 block is re-compressed
   and verified byte-for-byte).
2. :class:`DllImm32Patch` — modifies a 32-bit immediate constant inside ``game_plugin.dll``
   (verified via an 11-byte x86-64 instruction prefix + 2-byte jump opcode suffix).

Available patches
-----------------
``scout-priorities-sorting``
    Scouting -> Scout Priorities player list (``ScoutPrioritiesBlock``) ships with
    ``StreamedTable.DisableSorting = 1``, so no column header gets a click handler.
    The patch sets it to ``0`` (the Player Database table already uses ``0``).
    Full analysis: ``docs/FM27_SCOUTING_PRIORITIES_SORTING_FIX_TR.md``.

``scout-player-limit``
    Player Database / Scouting multi-select context menu enforces a hardcoded maximum of
    **50 players** in ``EvaluateScoutPlayersAction`` (``VA = 0x180FDE520``, check at
    ``VA = 0x180FDEBD4``, raw offset ``0x00FDDFD4``: ``cmp rcx, 0x198`` where
    ``0x198 = (50 + 1) * 8`` bytes in ``std::vector<Person*>``). When 51+ players are
    selected, it sets FourCC ``'tmpa'`` (*Too Many Players Action*) and disables scouting.
    The patch raises this limit to ``--max-players`` (default: ``5000``).
    Full analysis: ``docs/FM27_SCOUTING_50_PLAYER_LIMIT_FIX_TR.md``.

Usage
-----
::

    python -m fm26save.ui_patches list
    python -m fm26save.ui_patches status  scout-priorities-sorting
    python -m fm26save.ui_patches apply   scout-priorities-sorting [--dry-run]
    python -m fm26save.ui_patches restore scout-priorities-sorting

    python -m fm26save.ui_patches status  scout-player-limit
    python -m fm26save.ui_patches apply   scout-player-limit [--max-players 5000] [--dry-run]
    python -m fm26save.ui_patches restore scout-player-limit
    # optional: --fm-dir "C:\\...\\Football Manager 27"

Close the game before applying/restoring. A one-time ``<target>.bak`` copy of the
original file is created before the first write; ``restore`` copies it back.
Steam "Verify integrity of game files" or a game update also restores the original.
"""

from __future__ import annotations

import argparse
import hashlib
import shutil
import struct
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Union

from fm26save import unity_bundle

DEFAULT_FM27_DIR = Path(r"C:\Program Files (x86)\Steam\steamapps\common\Football Manager 27")
AA_DIR = Path("fm_Data/StreamingAssets/aa/StandaloneWindows64")
PLUGIN_DIR = Path("fm_Data/Plugins/x86_64")


@dataclass(frozen=True)
class BytePatch:
    key: str
    title: str
    bundle: str  #: file name inside fm_Data/StreamingAssets/aa/StandaloneWindows64
    offset: int  #: expected uncompressed offset of the byte (FM27 build of 11.11.2026)
    original: int
    patched: int
    anchor: bytes  #: unique serialized bytes near the target, used to re-locate after updates
    anchor_delta: int  #: offset - anchor position
    original_sha1: str  #: SHA1 of the untouched bundle the offsets were taken from
    notes: str = ""
    vta_name: str = ""  #: VisualTreeAsset object name for dynamic TypeTree resolution across updates
    table_name: str = ""  #: StreamedTable name inside the VTA (empty = first unsortable table in VTA)


@dataclass(frozen=True)
class DllImm32Patch:
    key: str
    title: str
    dll_name: str  #: file name inside fm_Data/Plugins/x86_64
    offset: int  #: raw file offset of the uint32_le immediate
    va: int  #: virtual address of the uint32_le immediate (image_base = 0x180000000)
    original_max_players: int  #: 50 -> imm32 = (50 + 1) * 8 = 0x198
    default_max_players: int  #: default replacement max_players (e.g. 5000 -> imm32 = 0x9C48)
    anchor: bytes  #: instruction bytes immediately preceding the imm32
    anchor_delta: int  #: offset - anchor position
    suffix: bytes  #: instruction bytes immediately following the imm32
    notes: str = ""


@dataclass(frozen=True)
class DllSquadPlannerPatch:
    key: str
    title: str
    dll_name: str  #: file name inside fm_Data/Plugins/x86_64
    offset: int  #: raw file offset of the 7-byte cmp+setae block (0x00FC58EA)
    va: int  #: virtual address (0x180FC64EA)
    original_max_players: int  #: 50 (cmp rdi, 0x33; setae al)
    default_max_players: int  #: 5000 (unlimited via xor al, al; nop, or exact 1..126 via imm8)
    anchor: bytes  #: 11-byte unique prefix (48 29 df 48 c1 ff 02 48 03 7d 08)
    anchor_delta: int  #: 11
    suffix: bytes  #: 5-byte suffix (41 80 7d 1c 00)
    notes: str = ""


@dataclass(frozen=True)
class DllFpsUnlockPatch:
    key: str
    title: str
    dll_name: str  #: "GameAssembly.dll" at FM27 root
    offset: int  #: primary offset in URPQualityManager::TrySetFrameRate (0x0038804C)
    va: int  #: virtual address of TrySetFrameRate patch (0x18038944C)
    tier_offset: int  #: offset in URPQualityManager::SetCurrentQualityTier (0x00386F2E)
    tier_va: int  #: virtual address of SetCurrentQualityTier 30->60 patch (0x18038832E)
    auto_perf_offset: int  #: offset in AutoPerformanceModeController::OnPerformanceModeChange (0x02095AD3)
    auto_perf_va: int  #: virtual address of OnPerformanceModeChange 30->60 patch (0x182096ED3)
    original_fps: int = 30
    default_fps: int = 60
    notes: str = ""


@dataclass(frozen=True)
class DllSmoothnessPatch:
    key: str
    title: str
    dll_name: str  #: "GameAssembly.dll" at FM27 root
    offset: int  #: primary offset in ShouldTransition (0x018DD550)
    va: int  #: primary VA (0x1818DE950)
    notes: str = ""


AnyPatch = Union[BytePatch, DllImm32Patch, DllSquadPlannerPatch, DllFpsUnlockPatch, DllSmoothnessPatch]

PATCHES: dict[str, AnyPatch] = {
    p.key: p
    for p in [
        BytePatch(
            key="scout-priorities-sorting",
            title="Gözlemcilik > Gözlemci Öncelikleri listesinde sütun sıralamasını aç (DisableSorting 1 -> 0)",
            bundle="ui-visualtreeassets_assets_globalvisualtreeassetpreload.bundle",
            offset=0x119D4F0,
            original=1,
            patched=0,
            # MovedItemBinding path string near DisableSorting in
            # ScoutPrioritiesBlock's StreamedTable/UxmlSerializedData
            anchor=b"Team.ScoutPriorities.SpecificallyScoutedPlayerMove",
            anchor_delta=-0x1C,
            original_sha1="3b7127c534efe003cce49dbff64a257591dfb227",
            notes=(
                "Liste sıralıyken sürükle-bırak ile öncelik değiştirmeyin (satır sırası = öncelik). "
                "Atanan gözlemci / kalan ilerleme / görev süresi sütunlarının sıralama yolu yoktur."
            ),
            vta_name="ScoutPrioritiesBlock",
            table_name="table",
        ),
        BytePatch(
            key="dof-transfer-targets-sorting",
            title="Futbol Direktörü (DoF) > Transfer Hedefleri ana tablosunda sütun sıralamasını aç (DisableSorting 1 -> 0)",
            bundle="ui-visualtreeassets_assets_gameworldvisualtreeassetpreload.bundle",
            offset=0x112E604,
            original=1,
            patched=0,
            anchor=bytes.fromhex(
                "26000000526563727569746d656e74446f465472616e73666572546172676574734d61696e426c6f636b000000000000000000000000000000000000050000002200"
            ),
            anchor_delta=0x5C38,
            original_sha1="3dc0197e669c7f89b509bdc4fb1787454012971e",
            notes="RecruitmentDoFTransferTargetsMainBlock içindeki 'dof-transfer-targets-table' tablosunda sütun başlığı sıralamasını etkinleştirir.",
            vta_name="RecruitmentDoFTransferTargetsMainBlock",
            table_name="dof-transfer-targets-table",
        ),
        BytePatch(
            key="dof-transfer-targets-global-sorting",
            title="Futbol Direktörü (DoF) > Transfer Hedefleri global tablo bloğunda sıralamayı aç (DisableSorting 1 -> 0)",
            bundle="ui-visualtreeassets_assets_globalvisualtreeassetpreload.bundle",
            offset=0x16447C4,
            original=1,
            patched=0,
            anchor=bytes.fromhex(
                "27000000526563727569746d656e74446f665472616e73666572546172676574735461626c65426c6f636b000000000000000000000000000000000002000000150000"
            ),
            anchor_delta=0x3088,
            original_sha1="3b7127c534efe003cce49dbff64a257591dfb227",
            notes="RecruitmentDofTransferTargetsTableBlock içindeki StreamedTable üzerinde sıralamayı etkinleştirir.",
            vta_name="RecruitmentDofTransferTargetsTableBlock",
            table_name="",
        ),
        BytePatch(
            key="set-piece-takers-sorting",
            title="Taktikler > Duran Top Kullanıcıları (StreamedTable_TakersList) tablosunda sıralamayı aç (DisableSorting 1 -> 0)",
            bundle="ui-visualtreeassets_assets_globalvisualtreeassetpreload.bundle",
            offset=0x12BAC50,
            original=1,
            patched=0,
            anchor=bytes.fromhex(
                "1b000000536574506965636554616b657273426c6f636b54656d706c6174650000000000000000000000000000000000020000001a0000"
            ),
            anchor_delta=0x16D4,
            original_sha1="3b7127c534efe003cce49dbff64a257591dfb227",
            notes="SetPieceTakersBlockTemplate içindeki 'StreamedTable_TakersList' tablosunda sütun sıralamasını etkinleştirir.",
            vta_name="SetPieceTakersBlockTemplate",
            table_name="StreamedTable_TakersList",
        ),
        BytePatch(
            key="penalty-takers-sorting",
            title="Taktikler > Penaltı Kullanıcıları (SetPiecePenaltyTakersTable) tablosunda sıralamayı aç (DisableSorting 1 -> 0)",
            bundle="ui-visualtreeassets_assets_gameworldvisualtreeassetpreload.bundle",
            offset=0x12C39B8,
            original=1,
            patched=0,
            anchor=bytes.fromhex(
                "180000004f6e546865506974636850656e616c74696573426c6f636b00000000000000000000000000000000070000001d000000"
            ),
            anchor_delta=0x8B6C,
            original_sha1="3dc0197e669c7f89b509bdc4fb1787454012971e",
            notes="OnThePitchPenaltiesBlock içindeki 'SetPiecePenaltyTakersTable' tablosunda sütun sıralamasını etkinleştirir.",
            vta_name="OnThePitchPenaltiesBlock",
            table_name="SetPiecePenaltyTakersTable",
        ),
        BytePatch(
            key="contract-similar-players-sorting",
            title="Sözleşme / Maaş Dağılımı > Benzer Süre Alan Oyuncular tablosunda sıralamayı aç (DisableSorting 1 -> 0)",
            bundle="ui-visualtreeassets_assets_globalvisualtreeassetpreload.bundle",
            offset=0x152DABC,
            original=1,
            patched=0,
            anchor=bytes.fromhex(
                "28000000436f6e7472616374427265616b646f776e46696e616e6369616c427265616b646f776e426c6f636b000000000000000000000000000000000400000019000000"
            ),
            anchor_delta=0x4390,
            original_sha1="3b7127c534efe003cce49dbff64a257591dfb227",
            notes="ContractBreakdownFinancialBreakdownBlock içindeki 'TablePlayersWithSimilarPlayingTime' tablosunda sıralamayı açar.",
            vta_name="ContractBreakdownFinancialBreakdownBlock",
            table_name="TablePlayersWithSimilarPlayingTime",
        ),
        BytePatch(
            key="club-all-staff-sorting",
            title="Kulüp > Tüm Personel / Görev Listesi (StreamedTable_JobsList) tablosunda sıralamayı aç (DisableSorting 1 -> 0)",
            bundle="ui-visualtreeassets_assets_gameworldvisualtreeassetpreload.bundle",
            offset=0x18990A8,
            original=1,
            patched=0,
            anchor=bytes.fromhex(
                "11000000436c7562416c6c5374616666426c6f636b000000000000000000000000000000000000000200000017"
            ),
            anchor_delta=0x152C,
            original_sha1="3dc0197e669c7f89b509bdc4fb1787454012971e",
            notes="ClubAllStaffBlock içindeki 'StreamedTable_JobsList' tablosunda sütun sıralamasını etkinleştirir.",
            vta_name="ClubAllStaffBlock",
            table_name="StreamedTable_JobsList",
        ),
        BytePatch(
            key="squad-planner-sorting",
            title="Kadro Planlayıcı (RecruitmentSquadPlannerTableBlock) kulüp tablosunda sıralamayı aç (DisableSorting 1 -> 0)",
            bundle="ui-visualtreeassets_assets_gameworldvisualtreeassetpreload.bundle",
            offset=0x1BE72AC,
            original=1,
            patched=0,
            anchor=bytes.fromhex(
                "21000000526563727569746d656e745371756164506c616e6e65725461626c65426c6f636b000000000000000000000000000000000000000100000011"
            ),
            anchor_delta=0x57A0,
            original_sha1="3dc0197e669c7f89b509bdc4fb1787454012971e",
            notes="RecruitmentSquadPlannerTableBlock içindeki 'club-table' tablosunda sütun sıralamasını etkinleştirir.",
            vta_name="RecruitmentSquadPlannerTableBlock",
            table_name="club-table",
        ),
        BytePatch(
            key="team-reserves-compact-sorting",
            title="Takım > Yedek / Alt Kadro Kompakt tablosunda sıralamayı aç (DisableSorting 1 -> 0)",
            bundle="ui-visualtreeassets_assets_gameworldvisualtreeassetpreload.bundle",
            offset=0xA163EC,
            original=1,
            patched=0,
            anchor=bytes.fromhex(
                "220000005465616d52657365727665735371756164436f6d706163745461626c65426c6f636b000000000000000000000000000000000000010000001800"
            ),
            anchor_delta=0xB30,
            original_sha1="3dc0197e669c7f89b509bdc4fb1787454012971e",
            notes="TeamReservesSquadCompactTableBlock içindeki StreamedTable üzerinde sütun sıralamasını etkinleştirir.",
            vta_name="TeamReservesSquadCompactTableBlock",
            table_name="",
        ),
        BytePatch(
            key="welcome-pack-best-xi-sorting",
            title="Kulüp Karşılama Paketi > En İyi 11 (WelcomePackBestXIBlock) tablosunda sıralamayı aç (DisableSorting 1 -> 0)",
            bundle="ui-visualtreeassets_assets_globalvisualtreeassetpreload.bundle",
            offset=0x174C424,
            original=1,
            patched=0,
            anchor=bytes.fromhex(
                "1600000057656c636f6d655061636b426573745849426c6f636b000000000000000000000000000000000000030000001f00"
            ),
            anchor_delta=0x2A38,
            original_sha1="3b7127c534efe003cce49dbff64a257591dfb227",
            notes="WelcomePackBestXIBlock içindeki 'PlayersTable' tablosunda sütun sıralamasını etkinleştirir.",
            vta_name="WelcomePackBestXIBlock",
            table_name="PlayersTable",
        ),
        DllImm32Patch(
            key="scout-player-limit",
            title="Oyuncu Merkezi / Gözlemcilik çoklu seçimde 50 oyuncu gözlemleme sınırını yükselt (cmp rcx, (N+1)*8)",
            dll_name="game_plugin.dll",
            offset=0x010546C7,
            va=0x1810552C7,
            original_max_players=50,
            default_max_players=500,
            # 0x1810552bc: 48 8b 4d e8          mov rcx, qword ptr [rbp - 0x18]
            # 0x1810552c0: 48 2b 4d e0          sub rcx, qword ptr [rbp - 0x20]
            # 0x1810552c4: 48 81 f9 <imm32>     cmp rcx, (max_players + 1) * 8
            # 0x1810552cb: 0f 83 e7 0b 00 00    jae 0x181055eb8
            anchor=bytes.fromhex("488b4de8482b4de04881f9"),
            anchor_delta=11,
            suffix=bytes.fromhex("0f83"),
            notes=(
                "Varsayılan olarak tek seferde 500 oyuncuya kadar gözlemleme (Rapor İste / Gözlemle) açılır. "
                "Özel bir sınır için --max-players <SAYI> parametresini kullanabilirsiniz."
            ),
        ),
        DllSquadPlannerPatch(
            key="squad-planner-limit",
            title="Kadro Planlayıcı (Squad Planner) mevki kutusu 50 oyuncu sınırını yükselt / kaldır (cmp rdi, 0x33; setae al)",
            dll_name="game_plugin.dll",
            offset=0x0103BE4A,
            va=0x18103CA4A,
            original_max_players=50,
            default_max_players=5000,
            # 0x18103ca3f: 48 29 df             sub rdi, rbx
            # 0x18103ca42: 48 c1 ff 02          sar rdi, 2
            # 0x18103ca46: 48 03 7d 08          add rdi, qword ptr [rbp + 8]
            # 0x18103ca4a: 48 83 ff 33          cmp rdi, 0x33  (51 = 50 + 1)
            # 0x18103ca4e: 0f 93 c0             setae al       (sets 'disa' = true when >= 51)
            # 0x18103ca51: 41 80 7d 1c 00       cmp byte ptr [r13 + 0x1c], 0
            anchor=bytes.fromhex("4829df48c1ff0248037d08"),
            anchor_delta=11,
            suffix=bytes.fromhex("41807d1c00"),
            notes=(
                "Kadro Planlayıcı mevki kutucuğuna ('posn', 'SPPT') aynı anda 50'den fazla oyuncu eklenmesini engelleyen "
                "sınırı değiştirir (1..126 arası tam sayı için cmp rdi, N+1; 127+ için xor al, al; nop ile sınırsız)."
            ),
        ),
        DllFpsUnlockPatch(
            key="fps-unlock-60",
            title="30 FPS kilidini kaldır ve 60 FPS'e sabitle (URPQualityManager::TrySetFrameRate + SetCurrentQualityTier + VSync böleni iptali)",
            dll_name="GameAssembly.dll",
            offset=0x0038804C,
            va=0x18038944C,
            tier_offset=0x00386F2E,
            tier_va=0x18038832E,
            auto_perf_offset=0x02095AD3,
            auto_perf_va=0x182096ED3,
            original_fps=30,
            default_fps=60,
            notes=(
                "Düşük/Çok Düşük kalite profillerindeki 30 FPS kilidini (mov eax, 30 -> 60), "
                "TrySetFrameRate içindeki 120Hz/60Hz VSyncCount=2 yarıya bölme kilidini (vSyncCount=0 + targetFrameRate=60) "
                "ve AutoPerformanceModeController 30 FPS düşüşünü 60 FPS'e yükseltir."
            ),
        ),
        DllSmoothnessPatch(
            key="ui-instant-smoothness",
            title="Arayüz (UI) 0ms anında panel geçişleri, panel kapanış GC takılması iptali ve tıklama/panel telemetri (Backtrace/Registry) yükü kaldırma",
            dll_name="GameAssembly.dll",
            offset=0x018DD550,
            va=0x1818DE950,
            notes=(
                "PanelManager::ShouldTransition, IsAnimationPreferenceAllowed, Panel::Open ve Panel::Close geçişlerini "
                "0ms (TransitionType.None) yapar; LowMemoryGarbageCollector::OnPanelClosed zorunlu GC tetiklemesini ve "
                "FMCrashReporter/BacktraceCrashReporter'ın her tıklama ve panel açılışında yaptığı UI ağacı taraması + "
                "senkron Windows Registry (PlayerPrefs.Save) yazma darboğazını devre dışı bırakır."
            ),
        ),
    ]
}

PATCH_ALIASES: dict[str, str] = {
    "scouting-priorities-sorting": "scout-priorities-sorting",
    "scouting-player-limit": "scout-player-limit",
    "squad-planner-player-limit": "squad-planner-limit",
    "fps-unlock": "fps-unlock-60",
    "fps-60": "fps-unlock-60",
    "30fps-to-60fps": "fps-unlock-60",
    "ui-instant-transitions": "ui-instant-smoothness",
    "smoothness-pack": "ui-instant-smoothness",
    "instant-ui": "ui-instant-smoothness",
}


def resolve_patch(name: str | None) -> AnyPatch | None:
    if not name:
        return None
    canonical = PATCH_ALIASES.get(name, name)
    return PATCHES.get(canonical)


def _bundle_path(fm_dir: Path, patch: BytePatch) -> Path:
    return fm_dir / AA_DIR / patch.bundle


def _dll_path(fm_dir: Path, patch: Union[DllImm32Patch, DllSquadPlannerPatch, DllFpsUnlockPatch, DllSmoothnessPatch]) -> Path:
    if isinstance(patch, (DllFpsUnlockPatch, DllSmoothnessPatch)):
        return fm_dir / patch.dll_name
    return fm_dir / PLUGIN_DIR / patch.dll_name


def _is_valid_bundle_backup(bak_path: Path, cur_stream: bytes) -> bool:
    """Return True only if ``bak_path`` exists and comes from the same bundle build as ``cur_stream``."""
    if not bak_path.exists():
        return False
    try:
        bak_stream = unity_bundle.decompress(bak_path)
        return len(bak_stream) == len(cur_stream) and bak_stream[:64] == cur_stream[:64]
    except Exception:
        return False


def _is_valid_dll_backup(bak_path: Path, dll_path: Path) -> bool:
    """Return True only if ``bak_path`` exists and matches ``dll_path`` file size and PE header."""
    if not bak_path.exists() or not dll_path.exists():
        return False
    try:
        if bak_path.stat().st_size != dll_path.stat().st_size:
            return False
        with bak_path.open("rb") as fb, dll_path.open("rb") as fd:
            return fb.read(512) == fd.read(512)
    except Exception:
        return False


_REFTREE_CACHE: dict[tuple[int, int], tuple[list[tuple[int, int, int, int, int]], dict[str, list[tuple[int, int, str, str, int, int]]]]] = {}


def _locate_via_typetree(stream: bytes, patch: BytePatch) -> int | None:
    """Dynamically locate ``DisableSorting`` inside ``patch.vta_name`` using the bundle's TypeTree."""
    if not patch.vta_name:
        return None
    cache_key = (id(stream), len(stream))
    if cache_key not in _REFTREE_CACHE:
        if len(_REFTREE_CACHE) >= 4:
            _REFTREE_CACHE.clear()
        _REFTREE_CACHE[cache_key] = _parse_bundle_reftrees_and_objs(stream)
    objs, ref_trees = _REFTREE_CACHE[cache_key]
    if "StreamedTable/UxmlSerializedData" not in ref_trees:
        return None
    st_nodes = ref_trees["StreamedTable/UxmlSerializedData"]
    top_children = [i for i, n in enumerate(st_nodes) if n[0] == 1]
    vta_bytes = struct.pack("<I", len(patch.vta_name)) + patch.vta_name.encode("utf-8")

    for _oi, (_idx, _pid, abs_off, bsize, _tid) in enumerate(objs):
        chunk = stream[abs_off : abs_off + bsize]
        if chunk[28 : 28 + len(vta_bytes)] != vta_bytes:
            continue
        pos = 0
        candidates: list[int] = []
        while True:
            fidx = chunk.find(b"StreamedTable/UxmlSerializedData", pos)
            if fidx < 0:
                break
            pos = fidx + 1
            p = fidx + 64
            fields: dict[str, object] = {}
            offsets: dict[str, int] = {}
            for c in top_children:
                cname = st_nodes[c][3]
                if cname == "references":
                    break
                start = p
                try:
                    p, val = _walk_typetree_node(st_nodes, chunk, p, c)
                except Exception:
                    break
                fields[cname] = val
                offsets[cname] = abs_off + start
            ds_off = offsets.get("DisableSorting")
            if ds_off is None:
                continue
            tname = str(fields.get("name") or "")
            if patch.table_name and tname == patch.table_name:
                return ds_off
            if not patch.table_name and fields.get("DisableSorting_UxmlAttributeFlags") == 1:
                return ds_off
            candidates.append(ds_off)
        if len(candidates) == 1:
            return candidates[0]
    return None


def _locate(stream: bytes, patch: BytePatch) -> int:
    """Return the uncompressed offset of the target byte (validated via anchor and TypeTree)."""
    a = patch.offset - patch.anchor_delta
    if (
        0 <= a
        and patch.offset + 0x70 < len(stream)
        and stream[a : a + len(patch.anchor)] == patch.anchor
        and stream[patch.offset] in (patch.original, patch.patched)
        and stream[patch.offset + 0x70] == 1
    ):
        return patch.offset
    tt_off = _locate_via_typetree(stream, patch)
    if tt_off is not None:
        return tt_off
    hits = []
    start = 0
    while (i := stream.find(patch.anchor, start)) >= 0:
        hits.append(i)
        start = i + 1
    if len(hits) != 1:
        raise RuntimeError(f"anchor {patch.anchor!r} found {len(hits)} times - unknown game version, aborting")
    return hits[0] + patch.anchor_delta


def _locate_dll_imm32(path: Path, patch: DllImm32Patch) -> int:
    """Return the raw file offset of the 4-byte immediate inside game_plugin.dll."""
    a = patch.offset - patch.anchor_delta
    window_len = len(patch.anchor) + 4 + len(patch.suffix)
    with path.open("rb") as f:
        f.seek(a)
        window = f.read(window_len)
    if (
        len(window) == window_len
        and window[: len(patch.anchor)] == patch.anchor
        and window[len(patch.anchor) + 4 :] == patch.suffix
    ):
        return patch.offset

    data = path.read_bytes()
    hits = []
    start = 0
    while (i := data.find(patch.anchor, start)) >= 0:
        suf_start = i + len(patch.anchor) + 4
        if data[suf_start : suf_start + len(patch.suffix)] == patch.suffix:
            hits.append(i)
        start = i + 1
    if len(hits) != 1:
        raise RuntimeError(
            f"anchor {patch.anchor.hex()} + imm32 + {patch.suffix.hex()} found {len(hits)} times "
            f"in {path.name} - unknown game version, aborting"
        )
    return hits[0] + patch.anchor_delta


def _locate_dll_squad_planner(path: Path, patch: DllSquadPlannerPatch) -> int:
    """Return the raw file offset of the 7-byte cmp+setae block inside game_plugin.dll."""
    a = patch.offset - patch.anchor_delta
    window_len = len(patch.anchor) + 7 + len(patch.suffix)
    with path.open("rb") as f:
        f.seek(a)
        window = f.read(window_len)
    if (
        len(window) == window_len
        and window[: len(patch.anchor)] == patch.anchor
        and window[len(patch.anchor) + 7 :] == patch.suffix
    ):
        return patch.offset

    data = path.read_bytes()
    hits = []
    start = 0
    while (i := data.find(patch.anchor, start)) >= 0:
        suf_start = i + len(patch.anchor) + 7
        if data[suf_start : suf_start + len(patch.suffix)] == patch.suffix:
            hits.append(i)
        start = i + 1
    if len(hits) != 1:
        raise RuntimeError(
            f"anchor {patch.anchor.hex()} + 7B + {patch.suffix.hex()} found {len(hits)} times "
            f"in {path.name} - unknown game version, aborting"
        )
    return hits[0] + patch.anchor_delta


def _decode_squad_planner_block(block7: bytes, orig_max: int = 50) -> tuple[str, int | None, bool]:
    """Decode the 7-byte Squad Planner check block into `(state, max_players, is_patched)`."""
    if len(block7) != 7 or block7[:3] != b"\x48\x83\xff":
        return f"UNKNOWN({block7.hex()})", None, False
    imm8 = block7[3]
    tail3 = block7[4:7]
    if tail3 == b"\x0f\x93\xc0" and 2 <= imm8 <= 127:
        mp = imm8 - 1
        if mp == orig_max:
            return "ORIGINAL", mp, False
        return f"PATCHED(max_players={mp})", mp, True
    if tail3 == b"\x30\xc0\x90":
        return "PATCHED(unlimited=5000)", 5000, True
    return f"UNKNOWN({block7.hex()})", None, False


def _encode_squad_planner_block(target_max: int) -> bytes:
    """Encode the 7-byte Squad Planner check block for `target_max`."""
    if 1 <= target_max <= 126:
        return bytes([0x48, 0x83, 0xFF, target_max + 1, 0x0F, 0x93, 0xC0])
    # Unlimited (xor al, al; nop) for 127+
    return bytes([0x48, 0x83, 0xFF, 0x7F, 0x30, 0xC0, 0x90])


def _status_dll(fm_dir: Path, patch: DllImm32Patch) -> str:
    path = _dll_path(fm_dir, patch)
    off = _locate_dll_imm32(path, patch)
    with path.open("rb") as f:
        f.seek(off)
        imm32 = struct.unpack("<I", f.read(4))[0]
    orig_imm32 = (patch.original_max_players + 1) * 8
    max_players = (imm32 // 8) - 1 if (imm32 >= 8 and imm32 % 8 == 0) else None
    if imm32 == orig_imm32:
        state = "ORIGINAL"
    elif max_players is not None:
        state = f"PATCHED(max_players={max_players})"
    else:
        state = f"UNKNOWN({imm32:#x})"
    bak = path.with_name(path.name + ".bak")
    valid_bak = _is_valid_dll_backup(bak, path)
    print(
        f"[{patch.key}] {path.name}: imm32 @ {off:#x} (VA {patch.va:#x}) = {imm32:#x} "
        f"(max_players={max_players}) -> {state}; backup: {'yes' if valid_bak else ('stale' if bak.exists() else 'no')}"
    )
    return state


def _status_dll_squad_planner(fm_dir: Path, patch: DllSquadPlannerPatch) -> str:
    path = _dll_path(fm_dir, patch)
    off = _locate_dll_squad_planner(path, patch)
    with path.open("rb") as f:
        f.seek(off)
        block7 = f.read(7)
    state, max_players, _ = _decode_squad_planner_block(block7, patch.original_max_players)
    bak = path.with_name(path.name + ".bak")
    valid_bak = _is_valid_dll_backup(bak, path)
    print(
        f"[{patch.key}] {path.name}: block7 @ {off:#x} (VA {patch.va:#x}) = {block7.hex()} "
        f"(max_players={max_players}) -> {state}; backup: {'yes' if valid_bak else ('stale' if bak.exists() else 'no')}"
    )
    return state


_FPS_TRY_ORIG7 = bytes.fromhex("f20f2cc083fbff")
_FPS_TRY_PRE2 = bytes.fromhex("33c9")
_FPS_TRY_SUF22 = bytes.fromhex("74143bc37c1b99f7fb85d2751483f8047f0f8bc8eb0b")
_FPS_TIER_PRE14 = bytes.fromhex("83ff02740ab83c00000083ff037505")
_FPS_TIER_SUF4 = bytes.fromhex("33d28bc8")
_FPS_AUTO_PRE8 = bytes.fromhex("83fa05b9ffffffff")
_FPS_AUTO_SUF5 = bytes.fromhex("0f44c833d2")


def _locate_dll_fps_unlock(path: Path, patch: DllFpsUnlockPatch) -> tuple[int, int, int]:
    """Return `(try_off, tier_off, auto_off)` inside ``GameAssembly.dll``."""
    with path.open("rb") as f:
        f.seek(patch.offset - 2)
        w_try = f.read(2 + 7 + len(_FPS_TRY_SUF22))
        f.seek(patch.tier_offset - len(_FPS_TIER_PRE14))
        w_tier = f.read(len(_FPS_TIER_PRE14) + 5 + len(_FPS_TIER_SUF4))
        f.seek(patch.auto_perf_offset - len(_FPS_AUTO_PRE8))
        w_auto = f.read(len(_FPS_AUTO_PRE8) + 5 + len(_FPS_AUTO_SUF5))
    if (
        w_try[:2] == _FPS_TRY_PRE2
        and w_try[9:] == _FPS_TRY_SUF22
        and w_tier[: len(_FPS_TIER_PRE14)] == _FPS_TIER_PRE14
        and w_tier[len(_FPS_TIER_PRE14) + 5 :] == _FPS_TIER_SUF4
        and w_auto[: len(_FPS_AUTO_PRE8)] == _FPS_AUTO_PRE8
        and w_auto[len(_FPS_AUTO_PRE8) + 5 :] == _FPS_AUTO_SUF5
    ):
        return patch.offset, patch.tier_offset, patch.auto_perf_offset

    data = path.read_bytes()
    s2_idx = data.find(_FPS_TRY_SUF22)
    if s2_idx < 9 or data[s2_idx - 9 : s2_idx - 7] != _FPS_TRY_PRE2:
        raise RuntimeError("TrySetFrameRate anchor not found in GameAssembly.dll")
    try_off = s2_idx - 7

    t1_idx = data.find(_FPS_TIER_PRE14)
    if t1_idx < 0 or data[t1_idx + len(_FPS_TIER_PRE14) + 5 : t1_idx + len(_FPS_TIER_PRE14) + 9] != _FPS_TIER_SUF4:
        raise RuntimeError("SetCurrentQualityTier anchor not found in GameAssembly.dll")
    tier_off = t1_idx + len(_FPS_TIER_PRE14)

    a3_idx = data.find(_FPS_AUTO_PRE8)
    auto_off = -1
    while a3_idx >= 0:
        cand = a3_idx + len(_FPS_AUTO_PRE8)
        if data[cand + 5 : cand + 10] == _FPS_AUTO_SUF5 and data[cand] == 0xB8:
            auto_off = cand
            break
        a3_idx = data.find(_FPS_AUTO_PRE8, a3_idx + 1)
    if auto_off < 0:
        raise RuntimeError("AutoPerformanceModeController anchor not found in GameAssembly.dll")
    return try_off, tier_off, auto_off


def _decode_fps_unlock(try7: bytes, tier5: bytes, auto5: bytes, orig_fps: int = 30) -> tuple[str, int | None, bool]:
    orig5 = b"\xb8" + struct.pack("<I", orig_fps)
    if try7 == _FPS_TRY_ORIG7 and tier5 == orig5 and auto5 == orig5:
        return "ORIGINAL", orig_fps, False
    if (
        len(try7) == 7
        and try7[0] == 0xBB
        and try7[5:7] == b"\xeb\x21"
        and len(tier5) == 5
        and tier5[0] == 0xB8
        and len(auto5) == 5
        and auto5[0] == 0xB8
    ):
        fps1 = struct.unpack_from("<I", try7, 1)[0]
        fps2 = struct.unpack_from("<I", tier5, 1)[0]
        fps3 = struct.unpack_from("<I", auto5, 1)[0]
        if fps1 == fps2 == fps3:
            return f"PATCHED(fps={fps1})", fps1, True
    return f"UNKNOWN(try={try7.hex()},tier={tier5.hex()},auto={auto5.hex()})", None, False


def _sync_windows_registry_fps(target_fps: int) -> bool:
    if sys.platform != "win32":
        return False
    try:
        import winreg

        with winreg.OpenKey(
            winreg.HKEY_CURRENT_USER,
            r"Software\Sports Interactive\Football Manager 27",
            0,
            winreg.KEY_READ | winreg.KEY_WRITE,
        ) as k:
            val_name = "CustomTier.FrameRate_h4118196781"
            winreg.SetValueEx(k, val_name, 0, winreg.REG_DWORD, int(target_fps))
            return True
    except Exception:
        return False


def _status_dll_fps_unlock(fm_dir: Path, patch: DllFpsUnlockPatch) -> str:
    path = _dll_path(fm_dir, patch)
    try_off, tier_off, auto_off = _locate_dll_fps_unlock(path, patch)
    with path.open("rb") as f:
        f.seek(try_off)
        try7 = f.read(7)
        f.seek(tier_off)
        tier5 = f.read(5)
        f.seek(auto_off)
        auto5 = f.read(5)
    state, fps_val, _ = _decode_fps_unlock(try7, tier5, auto5, patch.original_fps)
    bak = path.with_name(path.name + ".bak")
    valid_bak = _is_valid_dll_backup(bak, path)
    print(
        f"[{patch.key}] {path.name}: TrySetFrameRate @ {try_off:#x} (VA {patch.va:#x})={try7.hex()}, "
        f"SetCurrentQualityTier @ {tier_off:#x} (VA {patch.tier_va:#x})={tier5.hex()}, "
        f"AutoPerf @ {auto_off:#x} (VA {patch.auto_perf_va:#x})={auto5.hex()} "
        f"(fps={fps_val}) -> {state}; backup: {'yes' if valid_bak else ('stale' if bak.exists() else 'no')}"
    )
    return state


_SMOOTHNESS_SITES: list[tuple[str, int, bytes, bytes, bytes]] = [
    (
        "ShouldTransition",
        0x018DD550,
        bytes.fromhex("48895c2408"),
        bytes.fromhex("31c0c39090"),
        bytes.fromhex("4889742410574883ec60488b4210498b"),
    ),
    (
        "IsAnimationPreferenceAllowed",
        0x018D7AD0,
        bytes.fromhex("40534883ec40"),
        bytes.fromhex("31c0c3909090"),
        bytes.fromhex("33c9488bdae800850b004885c074494c"),
    ),
    (
        "Panel_Open_TransitionType",
        0x018E305F,
        bytes.fromhex("8bf2"),
        bytes.fromhex("31f6"),
        bytes.fromhex("498bf833d2488bd9e84212000084c074"),
    ),
    (
        "Panel_Close_TransitionType",
        0x018E23EE,
        bytes.fromhex("8bf2"),
        bytes.fromhex("31f6"),
        bytes.fromhex("488981f8020000488bf94881c1f80200"),
    ),
    (
        "LowMemoryGC_OnPanelClosed",
        0x0091F2E0,
        bytes.fromhex("48895c2408"),
        bytes.fromhex("c390909090"),
        bytes.fromhex("574883ec4080791c00488bfa488bd975"),
    ),
    (
        "FMCrashReporter_RegisterEvents",
        0x00A305B0,
        bytes.fromhex("48895c2408"),
        bytes.fromhex("c390909090"),
        bytes.fromhex("4889742410574883ec50488bf90f57c033c033c90f11442420488944"),
    ),
    (
        "Backtrace_SetAttribute",
        0x01905E00,
        bytes.fromhex("48895c2408"),
        bytes.fromhex("c390909090"),
        bytes.fromhex("4889742410574883ec20498bf8488bf2488bd94533c0488b492033d2"),
    ),
    (
        "Backtrace_AddBreadcrumb",
        0x01905120,
        bytes.fromhex("48895c2408"),
        bytes.fromhex("c390909090"),
        bytes.fromhex("4889742410574883ec30498bf8488bf2488bd94533c0488b492033d2"),
    ),
]


def _locate_dll_smoothness(path: Path) -> list[tuple[str, int, bytes, bytes]]:
    """Return ``[(name, offset, orig_bytes, patched_bytes), ...]`` inside ``GameAssembly.dll``."""
    resolved: list[tuple[str, int, bytes, bytes]] = []
    need_full_scan = False
    with path.open("rb") as f:
        for name, off, orig_b, pat_b, suf_b in _SMOOTHNESS_SITES:
            f.seek(off)
            chunk = f.read(len(orig_b) + len(suf_b))
            if chunk[len(orig_b) :] == suf_b and chunk[: len(orig_b)] in (orig_b, pat_b):
                resolved.append((name, off, orig_b, pat_b))
            else:
                need_full_scan = True
                break
    if not need_full_scan:
        return resolved

    data = path.read_bytes()
    resolved.clear()
    for name, _off, orig_b, pat_b, suf_b in _SMOOTHNESS_SITES:
        idx = data.find(suf_b)
        found_off = -1
        while idx >= len(orig_b):
            cand = idx - len(orig_b)
            if data[cand : cand + len(orig_b)] in (orig_b, pat_b):
                found_off = cand
                break
            idx = data.find(suf_b, idx + 1)
        if found_off < 0:
            raise RuntimeError(f"Smoothness anchor {name!r} not found in {path.name}")
        resolved.append((name, found_off, orig_b, pat_b))
    return resolved


def _clean_registry_telemetry_and_animations() -> int:
    """Zero UI animation keys and purge ``bt-*`` / ``backtrace-scoped-attributes`` telemetry keys from Registry."""
    if sys.platform != "win32":
        return 0
    removed = 0
    try:
        import winreg

        with winreg.OpenKey(
            winreg.HKEY_CURRENT_USER,
            r"Software\Sports Interactive\Football Manager 27",
            0,
            winreg.KEY_READ | winreg.KEY_WRITE,
        ) as k:
            for val_name, dword_val in (
                ("AnimateMenus_h2571988318", 0),
                ("AnimateReports_h1548968323", 0),
                ("AnimateCards_h2579090937", 0),
                ("CanSkipSplashVideos_h372891487", 1),
            ):
                try:
                    winreg.SetValueEx(k, val_name, 0, winreg.REG_DWORD, dword_val)
                except OSError:
                    pass
            n_vals = winreg.QueryInfoKey(k)[1]
            to_delete: list[str] = []
            for i in range(n_vals):
                vname = winreg.EnumValue(k, i)[0]
                if vname.startswith(("bt-", "backtrace-scoped-attributes")):
                    to_delete.append(vname)
            for vname in to_delete:
                try:
                    winreg.DeleteValue(k, vname)
                    removed += 1
                except OSError:
                    pass
    except Exception:
        pass
    return removed


def _status_dll_smoothness(fm_dir: Path, patch: DllSmoothnessPatch) -> str:
    path = _dll_path(fm_dir, patch)
    sites = _locate_dll_smoothness(path)
    patched_cnt = 0
    orig_cnt = 0
    with path.open("rb") as f:
        for _name, off, orig_b, pat_b in sites:
            f.seek(off)
            cur_b = f.read(len(orig_b))
            if cur_b == pat_b:
                patched_cnt += 1
            elif cur_b == orig_b:
                orig_cnt += 1
    if patched_cnt == len(sites):
        state = f"PATCHED({patched_cnt}/{len(sites)} sites)"
    elif orig_cnt == len(sites):
        state = "ORIGINAL"
    else:
        state = f"PARTIAL({patched_cnt}/{len(sites)} patched)"
    bak = path.with_name(path.name + ".bak")
    valid_bak = _is_valid_dll_backup(bak, path)
    print(
        f"[{patch.key}] {path.name}: {patched_cnt}/{len(sites)} smoothness sites patched -> {state}; "
        f"backup: {'yes' if valid_bak else ('stale' if bak.exists() else 'no')}"
    )
    return state


def status(fm_dir: Path, patch: AnyPatch) -> str:
    if isinstance(patch, DllImm32Patch):
        return _status_dll(fm_dir, patch)
    if isinstance(patch, DllSquadPlannerPatch):
        return _status_dll_squad_planner(fm_dir, patch)
    if isinstance(patch, DllFpsUnlockPatch):
        return _status_dll_fps_unlock(fm_dir, patch)
    if isinstance(patch, DllSmoothnessPatch):
        return _status_dll_smoothness(fm_dir, patch)
    path = _bundle_path(fm_dir, patch)
    stream = unity_bundle.decompress(path)
    off = _locate(stream, patch)
    value = stream[off]
    state = {patch.original: "ORIGINAL", patch.patched: "PATCHED"}.get(value, f"UNKNOWN({value:#x})")
    bak = path.with_name(path.name + ".bak")
    valid_bak = _is_valid_bundle_backup(bak, stream)
    print(
        f"[{patch.key}] {path.name}: byte @ {off:#x} = {value:#x} -> {state}; "
        f"backup: {'yes' if valid_bak else ('stale' if bak.exists() else 'no')}"
    )
    return state


def _apply_dll_squad_planner(
    fm_dir: Path,
    patch: DllSquadPlannerPatch,
    dry_run: bool = False,
    max_players: int | None = None,
) -> int:
    target_max = patch.default_max_players if max_players is None else max_players
    if not (1 <= target_max <= 100_000):
        print(f"[{patch.key}] invalid --max-players {target_max} (must be between 1 and 100000)")
        return 2
    target_bytes = _encode_squad_planner_block(target_max)
    path = _dll_path(fm_dir, patch)
    off = _locate_dll_squad_planner(path, patch)
    with path.open("rb") as f:
        f.seek(off)
        cur_block = f.read(7)
    _state, cur_max, _ = _decode_squad_planner_block(cur_block, patch.original_max_players)
    if cur_block == target_bytes:
        print(f"[{patch.key}] already patched to max_players={target_max}")
        return 0
    if cur_max is None:
        print(f"[{patch.key}] unexpected instruction bytes {cur_block.hex()} @ {off:#x} - aborting")
        return 2
    if dry_run:
        print(f"[{patch.key}] dry run - nothing written")
        return 0
    bak = path.with_name(path.name + ".bak")
    if not _is_valid_dll_backup(bak, path):
        shutil.copy2(path, bak)
    _write_dll_bytes_at_offsets(path, bak, [(off, target_bytes)])
    print(f"[{patch.key}] patched: {path} (max_players={target_max})")
    return 0


def _apply_dll(
    fm_dir: Path,
    patch: DllImm32Patch,
    dry_run: bool = False,
    max_players: int | None = None,
) -> int:
    target_max = patch.default_max_players if max_players is None else max_players
    if not (1 <= target_max <= 100_000):
        print(f"[{patch.key}] invalid --max-players {target_max} (must be between 1 and 100000)")
        return 2
    target_imm32 = (target_max + 1) * 8
    target_bytes = struct.pack("<I", target_imm32)

    path = _dll_path(fm_dir, patch)
    off = _locate_dll_imm32(path, patch)
    with path.open("rb") as f:
        f.seek(off)
        cur_imm32 = struct.unpack("<I", f.read(4))[0]
    cur_max = (cur_imm32 // 8) - 1 if (cur_imm32 >= 8 and cur_imm32 % 8 == 0) else None

    if cur_imm32 == target_imm32:
        print(f"[{patch.key}] already patched to max_players={target_max} (imm32={target_imm32:#x})")
        return 0
    if cur_max is None:
        print(f"[{patch.key}] unexpected imm32 {cur_imm32:#x} @ {off:#x} - aborting")
        return 2

    print(
        f"[{patch.key}] verified instruction anchor @ {off - patch.anchor_delta:#x}; "
        f"imm32 @ {off:#x} (VA {patch.va:#x}): {cur_imm32:#x} (max_players={cur_max}) -> "
        f"{target_imm32:#x} (max_players={target_max})"
    )
    if dry_run:
        print(f"[{patch.key}] dry run - nothing written")
        return 0

    bak = path.with_name(path.name + ".bak")
    if not _is_valid_dll_backup(bak, path):
        shutil.copy2(path, bak)
        print(f"[{patch.key}] backup created: {bak}")

    _write_dll_bytes_at_offsets(path, bak, [(off, target_bytes)])

    # Re-verify anchor, immediate, and suffix in place
    verify_off = _locate_dll_imm32(path, patch)
    with path.open("rb") as f:
        f.seek(verify_off)
        new_imm32 = struct.unpack("<I", f.read(4))[0]
    if new_imm32 != target_imm32:
        raise RuntimeError(f"verification failed: expected {target_imm32:#x}, got {new_imm32:#x}")

    print(f"[{patch.key}] patched: {path} (max_players={target_max})")
    if patch.notes:
        print(f"[{patch.key}] NOT: {patch.notes}")
    return 0


def _write_dll_bytes_at_offsets(path: Path, bak: Path, writes: list[tuple[int, bytes]]) -> None:
    """Write ``(offset, data)`` pairs to ``path``; if locked by a running process on Windows, replace via rename."""
    try:
        with path.open("r+b") as f:
            for off, data in writes:
                f.seek(off)
                f.write(data)
            f.flush()
        return
    except PermissionError:
        old_running = path.with_name(path.name + ".old_running")
        if old_running.exists():
            try:
                old_running.unlink()
            except OSError:
                pass
        tmp = path.with_name(path.name + ".patched.tmp")
        shutil.copy2(path, tmp)
        with tmp.open("r+b") as f:
            for off, data in writes:
                f.seek(off)
                f.write(data)
            f.flush()
        path.rename(old_running)
        tmp.rename(path)
        try:
            old_running.unlink()
        except OSError:
            pass


def _apply_dll_fps_unlock(
    fm_dir: Path,
    patch: DllFpsUnlockPatch,
    dry_run: bool = False,
    target_fps: int | None = None,
) -> int:
    fps = patch.default_fps if target_fps is None else target_fps
    if not (30 <= fps <= 360):
        print(f"[{patch.key}] invalid target FPS {fps} (must be between 30 and 360)")
        return 2
    path = _dll_path(fm_dir, patch)
    try_off, tier_off, auto_off = _locate_dll_fps_unlock(path, patch)
    with path.open("rb") as f:
        f.seek(try_off)
        cur_try7 = f.read(7)
        f.seek(tier_off)
        cur_tier5 = f.read(5)
        f.seek(auto_off)
        cur_auto5 = f.read(5)
    state, cur_fps, _ = _decode_fps_unlock(cur_try7, cur_tier5, cur_auto5, patch.original_fps)
    if cur_fps is None:
        print(f"[{patch.key}] unexpected instruction bytes ({state}) - aborting")
        return 2

    new_try7 = b"\xbb" + struct.pack("<I", fps) + b"\xeb\x21"
    new_imm5 = b"\xb8" + struct.pack("<I", fps)
    if cur_try7 == new_try7 and cur_tier5 == new_imm5 and cur_auto5 == new_imm5:
        if not dry_run:
            _sync_windows_registry_fps(fps)
        print(f"[{patch.key}] already patched to fps={fps}")
        return 0

    print(
        f"[{patch.key}] verified 3 FPS lock sites in {path.name}: "
        f"TrySetFrameRate @ {try_off:#x}, SetCurrentQualityTier @ {tier_off:#x}, AutoPerf @ {auto_off:#x} "
        f"(fps={cur_fps} -> {fps}, vSyncCount=0)"
    )
    if dry_run:
        print(f"[{patch.key}] dry run - nothing written")
        return 0

    bak = path.with_name(path.name + ".bak")
    if not _is_valid_dll_backup(bak, path):
        shutil.copy2(path, bak)
        print(f"[{patch.key}] backup created: {bak}")

    _write_dll_bytes_at_offsets(
        path,
        bak,
        [(try_off, new_try7), (tier_off, new_imm5), (auto_off, new_imm5)],
    )

    reg_ok = _sync_windows_registry_fps(fps)
    print(f"[{patch.key}] patched: {path} (fps={fps}, registry_synced={reg_ok})")
    if patch.notes:
        print(f"[{patch.key}] NOT: {patch.notes}")
    return 0


def _restore_dll_fps_unlock(fm_dir: Path, patch: DllFpsUnlockPatch) -> int:
    path = _dll_path(fm_dir, patch)
    try_off, tier_off, auto_off = _locate_dll_fps_unlock(path, patch)
    orig5 = b"\xb8" + struct.pack("<I", patch.original_fps)
    with path.open("rb") as f:
        f.seek(try_off)
        cur_try7 = f.read(7)
        f.seek(tier_off)
        cur_tier5 = f.read(5)
        f.seek(auto_off)
        cur_auto5 = f.read(5)
    if cur_try7 == _FPS_TRY_ORIG7 and cur_tier5 == orig5 and cur_auto5 == orig5:
        print(f"[{patch.key}] already at original state ({patch.original_fps} FPS)")
        return 0
    bak = path.with_name(path.name + ".bak")
    _write_dll_bytes_at_offsets(
        path,
        bak,
        [(try_off, _FPS_TRY_ORIG7), (tier_off, orig5), (auto_off, orig5)],
    )
    print(f"[{patch.key}] surgically restored {path.name} to original frame rate logic")
    return 0


def _apply_dll_smoothness(
    fm_dir: Path,
    patch: DllSmoothnessPatch,
    dry_run: bool = False,
) -> int:
    path = _dll_path(fm_dir, patch)
    sites = _locate_dll_smoothness(path)
    writes: list[tuple[int, bytes]] = []
    with path.open("rb") as f:
        for name, off, orig_b, pat_b in sites:
            f.seek(off)
            cur_b = f.read(len(orig_b))
            if cur_b == pat_b:
                continue
            if cur_b != orig_b:
                print(f"[{patch.key}] unexpected bytes at {name} ({off:#x}): {cur_b.hex()} - aborting")
                return 2
            writes.append((off, pat_b))
    if not writes:
        if not dry_run:
            _clean_registry_telemetry_and_animations()
        print(f"[{patch.key}] already patched ({len(sites)}/{len(sites)} sites)")
        return 0
    print(f"[{patch.key}] verified {len(sites)} smoothness/telemetry sites in {path.name} ({len(writes)} to write)")
    if dry_run:
        print(f"[{patch.key}] dry run - nothing written")
        return 0
    bak = path.with_name(path.name + ".bak")
    if not _is_valid_dll_backup(bak, path):
        shutil.copy2(path, bak)
        print(f"[{patch.key}] backup created: {bak}")
    _write_dll_bytes_at_offsets(path, bak, writes)
    purged = _clean_registry_telemetry_and_animations()
    print(f"[{patch.key}] patched: {path} ({len(sites)}/{len(sites)} sites, purged_registry_telemetry={purged})")
    if patch.notes:
        print(f"[{patch.key}] NOT: {patch.notes}")
    return 0


def _restore_dll_smoothness(fm_dir: Path, patch: DllSmoothnessPatch) -> int:
    path = _dll_path(fm_dir, patch)
    sites = _locate_dll_smoothness(path)
    writes: list[tuple[int, bytes]] = []
    with path.open("rb") as f:
        for _name, off, orig_b, _pat_b in sites:
            f.seek(off)
            cur_b = f.read(len(orig_b))
            if cur_b != orig_b:
                writes.append((off, orig_b))
    if not writes:
        print(f"[{patch.key}] already at original state")
        return 0
    bak = path.with_name(path.name + ".bak")
    _write_dll_bytes_at_offsets(path, bak, writes)
    print(f"[{patch.key}] surgically restored {len(writes)} sites in {path.name}")
    return 0


def apply(
    fm_dir: Path,
    patch: AnyPatch,
    dry_run: bool = False,
    max_players: int | None = None,
) -> int:
    if isinstance(patch, DllImm32Patch):
        return _apply_dll(fm_dir, patch, dry_run=dry_run, max_players=max_players)
    if isinstance(patch, DllSquadPlannerPatch):
        return _apply_dll_squad_planner(fm_dir, patch, dry_run=dry_run, max_players=max_players)
    if isinstance(patch, DllFpsUnlockPatch):
        return _apply_dll_fps_unlock(fm_dir, patch, dry_run=dry_run, target_fps=max_players)
    if isinstance(patch, DllSmoothnessPatch):
        return _apply_dll_smoothness(fm_dir, patch, dry_run=dry_run)

    path = _bundle_path(fm_dir, patch)
    bundle = unity_bundle.read_bundle(path)
    stream = unity_bundle.decompress(bundle)
    off = _locate(stream, patch)
    if stream[off] == patch.patched:
        print(f"[{patch.key}] already patched")
        return 0
    if stream[off] != patch.original:
        print(f"[{patch.key}] unexpected byte {stream[off]:#x} @ {off:#x} - aborting")
        return 2
    sha1 = hashlib.sha1(bundle.data).hexdigest()
    if sha1 != patch.original_sha1:
        print(f"[{patch.key}] note: bundle SHA1 {sha1} differs from the analysed build (anchor/TypeTree still matched)")

    new = unity_bundle.patch_bytes(bundle, {off: bytes([patch.patched])})
    tmp = path.with_name(path.name + ".patched.tmp")
    tmp.write_bytes(new)
    try:
        new_stream = unity_bundle.decompress(tmp)
        if len(new_stream) != len(stream):
            raise RuntimeError("decompressed length changed")
        diffs = [i for i in range(len(stream)) if stream[i] != new_stream[i]]
        if diffs != [off]:
            raise RuntimeError(f"verification failed, differing offsets: {[hex(d) for d in diffs[:10]]}")
        print(f"[{patch.key}] verified: only byte {off:#x} changed ({patch.original} -> {patch.patched}); "
              f"file size {len(bundle.data)} -> {len(new)}")
        if dry_run:
            print(f"[{patch.key}] dry run - nothing written")
            return 0
        bak = path.with_name(path.name + ".bak")
        if not _is_valid_bundle_backup(bak, stream):
            shutil.copy2(path, bak)
            print(f"[{patch.key}] backup created: {bak}")
        shutil.move(str(tmp), str(path))
        print(f"[{patch.key}] patched: {path}")
        if patch.notes:
            print(f"[{patch.key}] NOT: {patch.notes}")
        return 0
    finally:
        if tmp.exists():
            tmp.unlink()


def restore(fm_dir: Path, patch: AnyPatch) -> int:
    if isinstance(patch, DllImm32Patch):
        return _apply_dll(fm_dir, patch, dry_run=False, max_players=patch.original_max_players)
    if isinstance(patch, DllSquadPlannerPatch):
        return _apply_dll_squad_planner(fm_dir, patch, dry_run=False, max_players=patch.original_max_players)
    if isinstance(patch, DllFpsUnlockPatch):
        return _restore_dll_fps_unlock(fm_dir, patch)
    if isinstance(patch, DllSmoothnessPatch):
        return _restore_dll_smoothness(fm_dir, patch)
    path = _bundle_path(fm_dir, patch)
    stream: bytes | None = None
    if path.exists():
        try:
            bundle = unity_bundle.read_bundle(path)
            stream = unity_bundle.decompress(bundle)
            off = _locate(stream, patch)
            if stream[off] == patch.original:
                print(f"[{patch.key}] already at original value ({patch.original})")
                return 0
            new = unity_bundle.patch_bytes(bundle, {off: bytes([patch.original])})
            tmp = path.with_name(path.name + ".restored.tmp")
            tmp.write_bytes(new)
            shutil.move(str(tmp), str(path))
            print(f"[{patch.key}] surgically restored byte @ {off:#x} to {patch.original}")
            return 0
        except Exception:
            pass
    bak = path.with_name(path.name + ".bak")
    if not bak.exists():
        print(f"[{patch.key}] no backup at {bak}")
        return 1
    if stream is not None and not _is_valid_bundle_backup(bak, stream):
        print(f"[{patch.key}] backup {bak.name} is from an older game version; refusing to overwrite updated bundle")
        return 1
    shutil.copy2(bak, path)
    print(f"[{patch.key}] restored {path.name} from backup")
    return 0


def get_all_patches_status(fm_dir: Path) -> list[dict]:
    """Return structured status metadata for all registered patches in ``PATCHES``."""
    stream_cache: dict[str, bytes] = {}
    results: list[dict] = []
    for p in PATCHES.values():
        if isinstance(p, DllImm32Patch):
            path = _dll_path(fm_dir, p)
            bak = path.with_name(path.name + ".bak")
            if not path.exists():
                results.append({
                    "key": p.key,
                    "title": p.title,
                    "kind": "dll_imm32",
                    "target_file": p.dll_name,
                    "offset_hex": f"{p.offset:#x}",
                    "va_hex": f"{p.va:#x}",
                    "state": "MISSING",
                    "is_patched": False,
                    "current_value": None,
                    "default_value": p.default_max_players,
                    "original_value": p.original_max_players,
                    "backup_exists": bak.exists(),
                    "notes": p.notes,
                })
                continue
            off = p.offset
            try:
                off = _locate_dll_imm32(path, p)
                with path.open("rb") as f:
                    f.seek(off)
                    imm32 = struct.unpack("<I", f.read(4))[0]
                orig_imm32 = (p.original_max_players + 1) * 8
                max_players = (imm32 // 8) - 1 if (imm32 >= 8 and imm32 % 8 == 0) else None
                is_patched = imm32 != orig_imm32 and max_players is not None
                state = "ORIGINAL" if imm32 == orig_imm32 else (f"PATCHED({max_players})" if is_patched else f"UNKNOWN({imm32:#x})")
            except Exception as exc:
                state = f"ERROR({exc})"
                is_patched = False
                max_players = None
            results.append({
                "key": p.key,
                "title": p.title,
                "kind": "dll_imm32",
                "target_file": p.dll_name,
                "offset_hex": f"{off:#x}",
                "va_hex": f"{p.va:#x}",
                "state": state,
                "is_patched": is_patched,
                "current_value": max_players,
                "default_value": p.default_max_players,
                "original_value": p.original_max_players,
                "backup_exists": _is_valid_dll_backup(bak, path),
                "notes": p.notes,
            })
        elif isinstance(p, DllSquadPlannerPatch):
            path = _dll_path(fm_dir, p)
            bak = path.with_name(path.name + ".bak")
            if not path.exists():
                results.append({
                    "key": p.key,
                    "title": p.title,
                    "kind": "dll_squad_planner",
                    "target_file": p.dll_name,
                    "offset_hex": f"{p.offset:#x}",
                    "va_hex": f"{p.va:#x}",
                    "state": "MISSING",
                    "is_patched": False,
                    "current_value": None,
                    "default_value": p.default_max_players,
                    "original_value": p.original_max_players,
                    "backup_exists": bak.exists(),
                    "notes": p.notes,
                })
                continue
            off = p.offset
            try:
                off = _locate_dll_squad_planner(path, p)
                with path.open("rb") as f:
                    f.seek(off)
                    block7 = f.read(7)
                state, max_players, is_patched = _decode_squad_planner_block(block7, p.original_max_players)
            except Exception as exc:
                state = f"ERROR({exc})"
                is_patched = False
                max_players = None
            results.append({
                "key": p.key,
                "title": p.title,
                "kind": "dll_squad_planner",
                "target_file": p.dll_name,
                "offset_hex": f"{off:#x}",
                "va_hex": f"{p.va:#x}",
                "state": state,
                "is_patched": is_patched,
                "current_value": max_players,
                "default_value": p.default_max_players,
                "original_value": p.original_max_players,
                "backup_exists": _is_valid_dll_backup(bak, path),
                "notes": p.notes,
            })
        elif isinstance(p, DllFpsUnlockPatch):
            path = _dll_path(fm_dir, p)
            bak = path.with_name(path.name + ".bak")
            if not path.exists():
                results.append({
                    "key": p.key,
                    "title": p.title,
                    "kind": "dll_fps_unlock",
                    "target_file": p.dll_name,
                    "offset_hex": f"{p.offset:#x}",
                    "va_hex": f"{p.va:#x}",
                    "state": "MISSING",
                    "is_patched": False,
                    "current_value": None,
                    "default_value": p.default_fps,
                    "original_value": p.original_fps,
                    "backup_exists": bak.exists(),
                    "notes": p.notes,
                })
                continue
            try_off = p.offset
            try:
                try_off, tier_off, auto_off = _locate_dll_fps_unlock(path, p)
                with path.open("rb") as f:
                    f.seek(try_off)
                    try7 = f.read(7)
                    f.seek(tier_off)
                    tier5 = f.read(5)
                    f.seek(auto_off)
                    auto5 = f.read(5)
                state, cur_fps, is_patched = _decode_fps_unlock(try7, tier5, auto5, p.original_fps)
            except Exception as exc:
                state = f"ERROR({exc})"
                is_patched = False
                cur_fps = None
            results.append({
                "key": p.key,
                "title": p.title,
                "kind": "dll_fps_unlock",
                "target_file": p.dll_name,
                "offset_hex": f"{try_off:#x}",
                "va_hex": f"{p.va:#x}",
                "state": state,
                "is_patched": is_patched,
                "current_value": cur_fps,
                "default_value": p.default_fps,
                "original_value": p.original_fps,
                "backup_exists": _is_valid_dll_backup(bak, path),
                "notes": p.notes,
            })
        elif isinstance(p, DllSmoothnessPatch):
            path = _dll_path(fm_dir, p)
            bak = path.with_name(path.name + ".bak")
            if not path.exists():
                results.append({
                    "key": p.key,
                    "title": p.title,
                    "kind": "dll_smoothness",
                    "target_file": p.dll_name,
                    "offset_hex": f"{p.offset:#x}",
                    "va_hex": f"{p.va:#x}",
                    "state": "MISSING",
                    "is_patched": False,
                    "current_value": 0,
                    "default_value": len(_SMOOTHNESS_SITES),
                    "original_value": 0,
                    "backup_exists": bak.exists(),
                    "notes": p.notes,
                })
                continue
            patched_cnt = 0
            try:
                sites = _locate_dll_smoothness(path)
                with path.open("rb") as f:
                    for _name, off, orig_b, pat_b in sites:
                        f.seek(off)
                        if f.read(len(orig_b)) == pat_b:
                            patched_cnt += 1
                is_patched = patched_cnt == len(sites)
                state = f"PATCHED({patched_cnt}/{len(sites)})" if is_patched else ("ORIGINAL" if patched_cnt == 0 else f"PARTIAL({patched_cnt}/{len(sites)})")
            except Exception as exc:
                state = f"ERROR({exc})"
                is_patched = False
            results.append({
                "key": p.key,
                "title": p.title,
                "kind": "dll_smoothness",
                "target_file": p.dll_name,
                "offset_hex": f"{p.offset:#x}",
                "va_hex": f"{p.va:#x}",
                "state": state,
                "is_patched": is_patched,
                "current_value": patched_cnt,
                "default_value": len(_SMOOTHNESS_SITES),
                "original_value": 0,
                "backup_exists": _is_valid_dll_backup(bak, path),
                "notes": p.notes,
            })
        else:
            path = _bundle_path(fm_dir, p)
            bak = path.with_name(path.name + ".bak")
            if not path.exists():
                results.append({
                    "key": p.key,
                    "title": p.title,
                    "kind": "bundle_byte",
                    "target_file": p.bundle,
                    "offset_hex": f"{p.offset:#x}",
                    "state": "MISSING",
                    "is_patched": False,
                    "current_value": None,
                    "default_value": p.patched,
                    "original_value": p.original,
                    "backup_exists": bak.exists(),
                    "notes": p.notes,
                })
                continue
            off = p.offset
            valid_bak = False
            try:
                if p.bundle not in stream_cache:
                    stream_cache[p.bundle] = unity_bundle.decompress(path)
                stream = stream_cache[p.bundle]
                valid_bak = _is_valid_bundle_backup(bak, stream)
                off = _locate(stream, p)
                val = int(stream[off])
                is_patched = val == p.patched
                state = "PATCHED" if is_patched else ("ORIGINAL" if val == p.original else f"UNKNOWN({val:#x})")
            except Exception as exc:
                state = f"ERROR({exc})"
                is_patched = False
                val = None
            results.append({
                "key": p.key,
                "title": p.title,
                "kind": "bundle_byte",
                "target_file": p.bundle,
                "offset_hex": f"{off:#x}",
                "state": state,
                "is_patched": is_patched,
                "current_value": val,
                "default_value": p.patched,
                "original_value": p.original,
                "backup_exists": valid_bak,
                "notes": p.notes,
            })
    return results


def _parse_bundle_reftrees_and_objs(raw: bytes) -> tuple[list[tuple[int, int, int, int, int]], dict[str, list[tuple[int, int, str, str, int, int]]]]:
    """Parse UnityFS SerializedFile ObjectInfo table and RefTypes TypeTree nodes from decompressed stream."""
    data_offset = struct.unpack_from(">Q", raw, 32)[0]
    pos = 48
    end = raw.find(b"\x00", pos)
    pos = end + 1 + 5
    type_count = struct.unpack_from("<i", raw, pos)[0]
    pos += 4
    for _ in range(type_count):
        class_id = struct.unpack_from("<i", raw, pos)[0]
        script_type_index = struct.unpack_from("<h", raw, pos + 5)[0]
        pos += 7
        if class_id == 114 or script_type_index >= 0:
            pos += 16
        pos += 16
        nn, ssz = struct.unpack_from("<II", raw, pos)
        pos += 8 + nn * 32 + ssz
        dep_cnt = struct.unpack_from("<i", raw, pos)[0]
        pos += 4 + dep_cnt * 4

    obj_count = struct.unpack_from("<i", raw, pos)[0]
    pos += 4
    objs: list[tuple[int, int, int, int, int]] = []
    for i in range(obj_count):
        pos = (pos + 3) & ~3
        pid, bstart, bsize, tid = struct.unpack_from("<qQII", raw, pos)
        pos += 24
        objs.append((i, pid, data_offset + bstart, bsize, tid))

    script_count = struct.unpack_from("<i", raw, pos)[0]
    pos += 4
    for _ in range(script_count):
        pos += 4
        pos = (pos + 3) & ~3
        pos += 8

    ext_count = struct.unpack_from("<i", raw, pos)[0]
    pos += 4
    for _ in range(ext_count):
        e = raw.find(b"\x00", pos)
        pos = e + 1 + 16 + 4
        e2 = raw.find(b"\x00", pos)
        pos = e2 + 1

    ref_type_count = struct.unpack_from("<i", raw, pos)[0]
    pos += 4
    ref_trees: dict[str, list[tuple[int, int, str, str, int, int]]] = {}
    for _ in range(ref_type_count):
        class_id = struct.unpack_from("<i", raw, pos)[0]
        script_type_index = struct.unpack_from("<h", raw, pos + 5)[0]
        pos += 7
        if class_id == 114 or script_type_index >= 0:
            pos += 16
        pos += 16
        nn, ssz = struct.unpack_from("<II", raw, pos)
        pos += 8
        nodes_off = pos
        pos += nn * 32
        str_buf = raw[pos : pos + ssz]
        pos += ssz

        def get_rtstr(off: int, sb: bytes = str_buf) -> str:
            if off & 0x80000000:
                return f"common_{off & 0x7FFFFFFF}"
            e = sb.find(b"\x00", off)
            return sb[off:e].decode("ascii", errors="replace")

        nodes: list[tuple[int, int, str, str, int, int]] = []
        for i in range(nn):
            ver, lvl, tflags, t_off, n_off, bsz, idx, mflag, rhash = struct.unpack_from(
                "<HBBIiiiiQ", raw, nodes_off + i * 32
            )
            nodes.append((lvl, tflags, get_rtstr(t_off), get_rtstr(n_off), bsz, mflag))
        e1 = raw.find(b"\x00", pos)
        cls_name = raw[pos:e1].decode("utf-8", errors="replace")
        pos = e1 + 1
        e2 = raw.find(b"\x00", pos)
        pos = e2 + 1
        e3 = raw.find(b"\x00", pos)
        pos = e3 + 1
        ref_trees[cls_name] = nodes
    return objs, ref_trees


def _walk_typetree_node(
    nodes: list[tuple[int, int, str, str, int, int]],
    data: bytes,
    pos: int,
    node_idx: int = 0,
) -> tuple[int, object]:
    lvl, tflags, tname, nname, bsz, mflag = nodes[node_idx]
    children = []
    i = node_idx + 1
    while i < len(nodes) and nodes[i][0] > lvl:
        if nodes[i][0] == lvl + 1:
            children.append(i)
        i += 1
    if tname in ("common_840", "string"):
        slen = struct.unpack_from("<I", data, pos)[0]
        pos += 4
        sval = data[pos : pos + slen].decode("utf-8", errors="replace")
        pos += slen
        pos = (pos + 3) & ~3
        return pos, sval
    if tflags & 1:
        cnt = struct.unpack_from("<I", data, pos)[0]
        pos += 4
        elem_node = children[1]
        arr = []
        for _ in range(cnt):
            pos, ev = _walk_typetree_node(nodes, data, pos, elem_node)
            arr.append(ev)
        if mflag & 0x4000:
            pos = (pos + 3) & ~3
        return pos, arr
    if not children:
        if bsz == 1:
            v: object = data[pos]
        elif bsz == 2:
            v = struct.unpack_from("<H", data, pos)[0]
        elif bsz == 4:
            if tname in ("common_161", "float"):
                v = round(struct.unpack_from("<f", data, pos)[0], 2)
            else:
                v = struct.unpack_from("<i", data, pos)[0]
        elif bsz == 8:
            v = struct.unpack_from("<q", data, pos)[0]
        else:
            v = data[pos : pos + bsz].hex()
        pos += bsz
        if mflag & 0x4000:
            pos = (pos + 3) & ~3
        return pos, v
    if len(children) == 1 and nodes[children[0]][3] in ("common_49", "Array"):
        pos, arr = _walk_typetree_node(nodes, data, pos, children[0])
        if mflag & 0x4000:
            pos = (pos + 3) & ~3
        return pos, arr
    obj: dict[str, object] = {}
    for c in children:
        c_name = nodes[c][3]
        pos, cv = _walk_typetree_node(nodes, data, pos, c)
        obj[c_name] = cv
    if mflag & 0x4000:
        pos = (pos + 3) & ~3
    return pos, obj


def scan_all_streamed_tables(fm_dir: Path, only_unsortable_by_default: bool = True) -> list[dict]:
    """Scan all UI VisualTreeAsset preload bundles and list ``StreamedTable`` instances and their ``DisableSorting`` byte."""
    aa = fm_dir / AA_DIR
    if not aa.exists():
        return []
    items: list[dict] = []
    for bp in sorted(aa.glob("ui-visualtreeassets*.bundle")):
        bname = bp.name
        try:
            cur_stream = unity_bundle.decompress(bp)
            bak_path = bp.with_name(bp.name + ".bak")
            orig_stream = (
                unity_bundle.decompress(bak_path)
                if _is_valid_bundle_backup(bak_path, cur_stream)
                else cur_stream
            )
            objs, ref_trees = _parse_bundle_reftrees_and_objs(cur_stream)
        except Exception:
            continue
        if "StreamedTable/UxmlSerializedData" not in ref_trees:
            continue
        st_nodes = ref_trees["StreamedTable/UxmlSerializedData"]
        top_children = [i for i, n in enumerate(st_nodes) if n[0] == 1]

        for _oi, (_idx, pid, abs_off, bsize, _tid) in enumerate(objs):
            chunk = cur_stream[abs_off : abs_off + bsize]
            if b"StreamedTable/UxmlSerializedData" not in chunk:
                continue
            ln = struct.unpack_from("<I", chunk, 28)[0] if len(chunk) >= 32 else 0
            vta_name = chunk[32 : 32 + ln].decode("utf-8", "replace") if 0 < ln < 200 else "UnknownVTA"
            pos = 0
            while True:
                idx = chunk.find(b"StreamedTable/UxmlSerializedData", pos)
                if idx < 0:
                    break
                pos = idx + 1
                p = idx + 64
                fields: dict[str, object] = {}
                offsets: dict[str, int] = {}
                for c in top_children:
                    cname = st_nodes[c][3]
                    if cname == "references":
                        break
                    start = p
                    try:
                        p, val = _walk_typetree_node(st_nodes, chunk, p, c)
                    except Exception:
                        break
                    if not cname.endswith("_UxmlAttributeFlags"):
                        fields[cname] = val
                        offsets[cname] = abs_off + start
                ds_off = offsets.get("DisableSorting")
                if ds_off is None or ds_off >= len(cur_stream):
                    continue
                orig_ds = int(orig_stream[ds_off])
                cur_ds = int(cur_stream[ds_off])
                if only_unsortable_by_default and orig_ds != 1 and cur_ds != 1:
                    continue
                binding_obj = fields.get("Binding")
                binding_str = binding_obj.get("m_path", "") if isinstance(binding_obj, dict) else str(binding_obj or "")
                items.append({
                    "bundle": bname,
                    "vta_name": vta_name,
                    "path_id": pid,
                    "table_name": str(fields.get("name") or ""),
                    "binding": str(binding_str or ""),
                    "offset": ds_off,
                    "offset_hex": f"{ds_off:#x}",
                    "disable_sorting": cur_ds,
                    "original_disable_sorting": orig_ds,
                    "sorting_enabled": cur_ds == 0,
                    "is_modified": cur_ds != orig_ds,
                })
    return items


def set_streamed_table_sorting(fm_dir: Path, bundle_name: str, offset: int, disable_sorting: int) -> dict:
    """Set ``DisableSorting`` (`0` = sortable, `1` = disabled) at ``offset`` in ``bundle_name``."""
    if disable_sorting not in (0, 1):
        raise ValueError("disable_sorting must be 0 or 1")
    path = fm_dir / AA_DIR / bundle_name
    if not path.exists():
        raise FileNotFoundError(f"Bundle not found: {path}")
    bundle = unity_bundle.read_bundle(path)
    stream = unity_bundle.decompress(bundle)
    if not (0 <= offset < len(stream)):
        raise ValueError(f"Offset {offset:#x} out of range for {bundle_name}")
    # Verify that StreamedTable/UxmlSerializedData header precedes offset within 0x500 bytes
    window_start = max(0, offset - 0x500)
    if b"StreamedTable/UxmlSerializedData" not in stream[window_start:offset]:
        raise RuntimeError(f"Offset {offset:#x} is not inside a StreamedTable/UxmlSerializedData block")
    cur_val = int(stream[offset])
    if cur_val == disable_sorting:
        return {"ok": True, "changed": False, "bundle": bundle_name, "offset": offset, "disable_sorting": cur_val}
    new_bytes = unity_bundle.patch_bytes(bundle, {offset: bytes([disable_sorting])})
    bak = path.with_name(path.name + ".bak")
    if not _is_valid_bundle_backup(bak, stream):
        shutil.copy2(path, bak)
    tmp = path.with_name(path.name + ".patched.tmp")
    tmp.write_bytes(new_bytes)
    try:
        verify_stream = unity_bundle.decompress(tmp)
        if int(verify_stream[offset]) != disable_sorting:
            raise RuntimeError("Verification failed after patching StreamedTable")
        shutil.move(str(tmp), str(path))
    finally:
        if tmp.exists():
            tmp.unlink()
    return {"ok": True, "changed": True, "bundle": bundle_name, "offset": offset, "disable_sorting": disable_sorting}



def main(argv: list[str] | None = None) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(prog="python -m fm26save.ui_patches", description=__doc__.split("\n")[0])
    ap.add_argument("command", choices=["list", "status", "apply", "restore"])
    ap.add_argument("patch", nargs="?", help="patch key (see 'list')")
    ap.add_argument("--fm-dir", type=Path, default=DEFAULT_FM27_DIR, help="Football Manager 27 install directory")
    ap.add_argument("--dry-run", action="store_true", help="verify only, do not write")
    ap.add_argument(
        "--max-players",
        type=int,
        default=None,
        help="Replacement player limit for 'scout-player-limit' (default: 500) or target FPS for 'fps-unlock-60'",
    )
    ap.add_argument(
        "--target-fps",
        type=int,
        default=None,
        help="Target FPS for 'fps-unlock-60' (default: 60)",
    )
    args = ap.parse_args(argv)

    if args.command == "list":
        for p in PATCHES.values():
            target_desc = (
                f"dll: {p.dll_name}"
                if isinstance(p, (DllImm32Patch, DllSquadPlannerPatch, DllFpsUnlockPatch, DllSmoothnessPatch))
                else f"bundle: {p.bundle}"
            )
            print(f"{p.key:28s} {p.title}\n{'':28s} {target_desc}")
        return 0
    patch = resolve_patch(args.patch)
    if patch is None:
        ap.error(f"unknown patch {args.patch!r}; choose from {', '.join(PATCHES)}")
    if args.command == "status":
        status(args.fm_dir, patch)
        return 0
    if args.command == "apply":
        param = args.target_fps if args.target_fps is not None else args.max_players
        return apply(args.fm_dir, patch, dry_run=args.dry_run, max_players=param)
    return restore(args.fm_dir, patch)


if __name__ == "__main__":
    sys.exit(main())
