# `fm-toolkit` — Football Manager Save Parser, Reverse-Engineering Toolkit, Engine Formula Analyzer & Exporter

**`fm-toolkit`** is a Python library and CLI toolkit for parsing, decoding, diffing, analyzing, and exporting **Football Manager (`.fm`) save files** and **installation archives (`.fmf`, `.dat`, `.jsb`, `.edt`, `.usym`)**.

---

## Key Capabilities

1. **All 28 Structured Save Database Tables (`fm26save._core`):**
   - Built upon a vendored and extended copy of **[`rhiever/fmsave` v0.6.0](https://github.com/rhiever/fmsave)** (MIT License), providing binary readers for `players`, `contracts`, `suspensions`, `injuries`, `injury-types`, `player-season-stats`, `player-season-history`, `player-match-stats`, `clubs`, `managed-clubs`, `finances`, `sponsorships`, `facilities`, `stadiums`, `affiliates`, `staff`, `staff-lists`, `tactics`, `set-pieces`, `training`, `mentoring`, `job-vacancies`, `competitions`, `stages`, `league-tables`, `fixtures`, `competition-rules`, and `transfer-windows`.
2. **Decoded "Unknown" & Hidden Binary Fields (`fm26save.enrichment`):**
   - **Official Nation (`251` in `lang_update_db.dat` / `226` in `FM26_NATIONS`) & City (`58,349` Cities) Resolution:** Combines `FM26_NATIONS` with all `58,349` 0-based `city_id` records from `lang_update_db.dat` (`8_2.dat`) and `client_db.dat` (`table_2.dat`).
   - **Hidden Staff Attributes (`block_40`) & Job Role IDs (`r4`):** Decodes all `26` hidden `1..100` (`5`-step) staff attribute slots in `block_40` (mapped to `1..20` displayed scale via role-cluster heuristics) plus job role codes (`r4` in `constants.STAFF_ROLE_MAP`) and department memberships (`Medical`, `Coaching`, `Scouting`).
   - **Contract Bonus & Option Fields:** Decodes `money_a` (`signing_or_loyalty_fee`), `money_b` (`agent_fee`), `money_c` (`package_bonus`), `e12` (`option_or_reference_year`, with `1900` null-date sentinel handled), `e38` (Promised Squad Status), `e37`, `e39`, and `e8`.
   - **Post-Finance Corporate Facilities & Tail Words:** Decodes `offset +50` (Corporate Facilities `1..20`) alongside raw post-finance `u32` words at `+33`, `+41`, and `+45`.
   - **Player `PersonBlock` Relationships & Local Regions (`8_47.dat`):** Resolves all `16`-byte `(kind, role)` relation pairs (`(1,72)` Home-Grown Club, `(1,3)` Favoured Club, `(1,4)` Disliked Club, `(3,1)` Favoured Person via `pindex` lookup, `(3,2)` Disliked Person via `pindex` lookup, `(7,18)` Spoken Language & Proficiency, `(8,9)` Second Nationality, `(8,70)` Home-Grown Nation, and `(4,67)`/`(4,25)`/`(4,56)` Birth/Local Region via `load_official_local_region_map()` across all `2,527` official local regions in `8_47.dat`).
   - **Tactical Starting XI, Substitutes & Set-Piece Selectors:** Resolves `tactics_man.dat` `block.selectors` (`pindex + 1`) to exact player records.
3. **81-Section `\x02\x01fmf.` Container Unpacker & Extra `.dat` / `.cmt` Parsers (`fm26save.container`, `fm26save.extra_sections`):**
   - Unpacks the 26-byte `\x02\x01fmf.` container header and Zstandard trailer directory (`5 × u64` entry tuple), with deterministic binary parsers/scanners for `hall_of_fame.dat` (exact `03 03` variable-length trophy array & `<I` `hall_of_fame_points`), `board_takeover_manager.dat`, `shortlist_man.dat`, `contract_man.dat`, `agent_manager.dat`, `news.dat`, plus universal binary inspector `analyze_any_section()`.
4. **Official `.fmf` Engine Formulas & Empirical Save Estimators (`fm26save.formulas`):**
   - **Official Extracted `.fmf` / `.jsb` Models (`simatch.fmf`, `tables.fmf`, `training.fmf`):** 11 Shot-Type `xG` Logistic Regression models across 9 engine versions (`23_1_1_9`..`26_1_4_1`), Player Match Ratings (`start_value = 6.70`, 6 versions, 30 role coefficient profiles), Out-Of-Possession (`OP*`) `RolePosition` attribute bitmasks (`Frame #114`, `39` roles) & 2D Pitch Proximity grids (`Frame #115`, `118` entries), Match Momentum (`Frame #113`, `48` spatial rules), Quick Match Engine (`QME`) statistical distributions (`Frame #119`, `3,137` Poisson/Normal/Binned/Zero entries) & relevant attributes (`Frame #120`, `22` stat types), AI Team Selection Weights (`Frame #223`, `4` `TPS_*` profiles × `40` `TSF_*` factors), Height-to-Jumping/Aerial Reach tables (`tables.fmf`), and Training Item Effects (`training.fmf`).
   - **Heuristic & Empirical Save-Fitted Models:** Evaluates player suitability across **50 In-Possession roles (`93` Role × Duty variants)**, **39 Out-Of-Possession (`OP*`) roles**, **Dual-Role (`0.55 × IP + 0.45 × OOP`) combinations**, **10 Position Lines**, **6 Tactical Duties**, and **11 Tactical Archetypes**, plus empirical `CA`/`PA` positional weights and 80/20 train/test-validated log-linear OLS estimators for Transfer Value and Weekly Wage.
5. **All 12 Game Installation File Reverse-Engineering Systems (`fm26save.game_files`):**
   - **Systems 1–4 (`simatch.fmf`):** Quick Match Engine (`QME`) statistical distributions (`3,137` entries) & stat-relevant attributes (`22` stat types), Match Momentum spatial rules (`48` entries), Out-Of-Possession Role Attribute Scoring (`39` bitmasks) & 2D Pitch Proximity grids (`118` Role entries × `24` zones = `2,832` intervals), all `11` Shot-Type `xG` Logistic Regression models (`9` versions up to `26_1_4_1`), Frame `#116` Pre-Computed Ball Physics Table (`simatch/physics/ball/ball_physics_22_0_5_0.bta`, `3.28 MB`), `10` Tactical Style XML templates, `90` `.tac` (`\x03\x01cat.`) dual-formation presets & `11` `.stra` (`\x03\x01rts.`) strategy files (`Frames #121..#222`), and AI Team Selection Weights (`Frame #223`).
   - **System 5 (`editor.fmf`):** All `105` internal XML schema files (`#000..#104`), `444` Master Enum Groups (`#082`), and `2,405` FourCC entity properties.
   - **System 6 (`client_db.dat`, `lang_update_db.dat`, `server_db.dat`, `.edt`):** `100%` record-aligned joins across `client_db.dat` (`31` tables), `lang_update_db.dat` (`25` languages × `19` tables), and `server_db.dat` (`27` tables) — decoding **`96,343` Clubs** (reputation, facilities `1..20`, kits, year founded), **`58,349` Cities** (exact Lat/Lon, Altitude in feet, Attraction `1..20`, `100%` verified `city_id`/`uid` at `+32`), **`51,118` Stadiums** (`1,942,506 B = 22 B hdr/tail + 51,118 × 38 B` in `server_db/table_21.dat` & `11.77 MB` in `client_db/table_21.dat`), **`7,973` Competitions**, **`3,884` Awards**, **`2,527` Local Regions**, **`1,683` Derbies**, **`249` Nations (`server_db/table_10.dat`) / `251` Localized (`8_9.dat`)** (reputation, FIFA points, development state, economic factor, EU status), **`136` Injuries** (min/extra days, `1`-byte `u8` `match_sharpness_drop_pct` at `+16`, `flag_17` at `+17`, occurrence ratio, severity tier, contagious flag at `+31`), **`7` Continents**, **`1,080,159` Person Name Pool records** (`8person_names.dat`: `279,348` First + `764,619` Last + `36,247` Common names in `name_table_extra_0/1/2.dat`), and `16` permanent `.edt` rule files.
   - **System 7 (`media.fmf`, `training.fmf`, `simatchshared.fmf`):** `3,934` Press Conference questions (`media.fmf`), `300` Weekly Training Schedules (`training.fmf`), `74` RGB kit/hair/skin palette & crowd config frames (`simatchshared.fmf` `#000..#073`), and `135` Newgen appearance demographic rules (`#074`).
   - **System 8 (`il2cpp.usym`, `global-metadata.dat`):** `1,593,548` native symbol mappings and extracted C# engine symbols.
   - **System 9 (`basic_people_db.dat`, `people_db.dat`, `pl_hist_index/id/dt.dat`):** `100%` deterministic walk of all **`723,010` pre-game people** (`532,742` Players, `174,504` Staff, `9,872` Officials, `4,410` Player/Staff, `1,482` Agents), negative `PA` wonderkid distributions (`6` `PA = -10` and `22` `PA = -95` wonderkids with resolved names, clubs, nations, height/weight, and **8 hidden personality attributes** from `people_db.dat`), and the **3-file singly-linked list career history** (`522,004` indexed players and `4,344,855` × `44`-byte season rows in `pl_hist_dt.dat`).
   - **System 10 (`sicomps/comps.dbc`, `2620/dbc/*.dbc`, `2620/lnc/all/*.lnc`):** `1,442` `\x03\x01cbd.` binary TLV competition rule sets (`74.46 MB` decompressed), database `.dbc` patches, and `41` `.lnc` licensing/name-override files (`1,500+` directives).
   - **System 11 (`filters.fmf`, `achievements.fmf`, `leaderboards.fmf`, `settings.fmf`, `store.fmf`, `profanity_filter.fmf`, `languages.fmf`):** `445` `<record>` scouting/search filters (`2` XML files), `50` `<record>` achievement rules (`1` XML file), `28` `<record>` leaderboards (`1` XML file), `10` `<record>` preference schemas (`9` XML files), `3` `<record>` store configs (`2` XML files), `2` profanity filter wordlists, and `205.61 MB` master localization archive.
   - **System 12 (`shared/data/database/db/2300..2620` — Multi-Version Evolution):** Walks `100%` of all **`9` database versions** (`2300`, `2310`, `2320`, `2330`, `2340`, `2400`, `2430`, `2600`, `2620` — **`4,945,820` total person records** across `83`-byte FM23/FM24 structs and `84`-byte FM26 structs), comparing entity growth, `-10`/`-95` wonderkid cohorts, and player `CA`/`PA` trajectories across FM23 $\rightarrow$ FM24 $\rightarrow$ FM26.
6. **Byte-Level Save Differ (`fm26save.diff`) & Multi-Format Exporters (`fm26save.exporter`):**
   - Diff any two `.fm` saves across all 81 compressed sections (`diff_saves()`) and export any table or full save to **CSV (UTF-8-BOM)**, **JSON**, **JSONL**, or **SQLite (`.db`)**.
7. **FM27 Save Support (`fm26save._core._layouts.fm27_27_0_0`):**
   - Reads **FM27 `27.0.0+2486695`** saves alongside FM26 (shifted game-info / person-block offsets, `u16` staff-list counts, new mentoring-group framing); `FM26Editor` follows the same layout changes.
8. **Director of Football Mode (`fm26save.dof`, `fm26save.dof_web`):**
   - Coach tactical-identity profiler, head-coach candidate ranking, coach ↔ squad fit (autonomous XI + bench), capology / expiring contracts / transfer-target dashboard, safe `hire_head_coach` into a new `_DoF.fm` working copy, and a local web dashboard (`fm-toolkit dof serve`).
9. **IL2CPP / GameAssembly Binary Decompiler & Object Model Reporter (`fm26save.binary_decompiler`, `fm26save.decompiled_report`):**
   - Decodes **100% of all 1,283 files (`8.31 GB`)** in the FM27/FM26 installation: `global-metadata.dat` (**IL2CPP v31** for FM26 and **IL2CPP v39** for FM27), `GameAssembly.dll` method tables & x86-64 C# method disassembly (`--mode csharp-bodies` with `il2cpp.usym` `.cs:line` annotations across `121,695` mapped C# methods), `PropertyRegistration` FourCC names and the `*Reference` entity graph, `game_plugin.dll` `.pdata` (`139,131` C++ functions) + `224` `ActionContributor` & `58` `SearchFilter` vtables, `non_pl_hist_*.dat` (`3,527,045` non-player career rows), `summary.dat` (`96,171` club summaries), `lang_db_general.dat` & `lang_db.dat` (`401` Zstd frames / `229,555` localized rows × `25` languages), `constants.fmf`, `.fmf` lookup tables, all `69` Unity UI/Bindable bundles (`220` `TableFactory` classes, `2,102` `binding.*` column bindings, `592` `TableView` templates), **all `534` UnityFS `.bundle` archives (`8.24 GB` uncompressed / `764` CAB nodes)**, Unity Addressables `catalog.bin` (`29,020` keys) & `catalog_info.bin` (`37,582` keys), `fm_Data/manifest.dat` (`1,239` MD5 records), **`sianim` 3D match animation engine (`5,932` `CAT\x00` clips, `545,744` bone sections, `557,440` tracks, `5,819` `STAB` clip paths, `5,500` `.amd` motion-matching segments, `44` action schemas, `19` skeleton files)**, `7` Unity `SerializedFile v22` containers (`8,498` objects), and all `17` native PE64 binaries (`fm-toolkit decompile-binaries --mode dump|report|csharp-bodies|remaining`).
10. **Unity UI Bundle & `game_plugin.dll` Patches (`fm26save.unity_bundle`, `fm26save.ui_patches`):**
    - Surgical UnityFS/LZ4 block patcher and x86-64 instruction-anchored native binary patcher with backup, anchor re-location and byte-level verification. Ships **11 named patches** plus a universal **252 `StreamedTable` Sorting Unlocker**:
      - **FM27 Scouting 50-player selection limit unlocker** (`python -m fm26save.ui_patches apply scout-player-limit --max-players 5000`)
      - **FM27 Scout Priorities sorting fix** (`python -m fm26save.ui_patches apply scout-priorities-sorting`)
      - **9 Additional High-Value Table Sorting Unlockers** (`dof-transfer-targets-sorting`, `dof-transfer-targets-global-sorting`, `set-piece-takers-sorting`, `penalty-takers-sorting`, `contract-similar-players-sorting`, `club-all-staff-sorting`, `squad-planner-sorting`, `team-reserves-compact-sorting`, `welcome-pack-best-xi-sorting`)
      - **Universal `StreamedTable` Scanner (`scan_all_streamed_tables`, `set_streamed_table_sorting`):** Scans all `5` UI VisualTreeAsset preload bundles via TypeTree traversal and unlocks sorting (`DisableSorting = 1 -> 0`) on any of the **`252` unsortable tables** in FM27.
11. **All-in-One FM Studio Web Application (`fm26save.studio`, `fm26save.studio_ui`, `fm26save.game_localization`, `fm26save.game_optimizer`):**
    - Launchable via `python -m fm26save.cli studio` (`http://127.0.0.1:8780`), unifying:
      - **Pillar 1 — Save (`.fm`) & Pre-Game Installation Databases Visualizer & Live Editor:** Interactive explorer and live binary editor for all `28` structured save tables + `6` extra sections (`54,000+` players with 42 attributes, 14 positions, contract & injury/ban controls, clubs, finances, facilities, stadiums, staff with 26 hidden `block_40` attributes, league tables, 81 Zstd container sections, and pre-game `client_db.dat` / `people_db.dat` / `2300..2700` evolution).
      - **Pillar 2 — Game Optimization Suite (`fm26save.game_optimizer`):** Visual editor and 4 one-click presets for `fm_Data/boot.config` (`job-worker-count`, `gc-max-time-slice`, `gfx-enable-gfx-jobs`, `gfx-enable-native-gfx-jobs`, `wait-for-native-debugger`, `hdr-display-enabled`), 1-click Startup Intro Video / Promo Banner bypass (`7.58 MB`), URP rendering quality inspector, and `2300..2700` DB disk footprint analyzer.
      - **Pillar 3 — Game File & Binary/Bundle Patcher:** Visual dashboard for all `11` named `ui_patches` (with custom `max_players` input for `scout-player-limit`), all `252` `StreamedTable` sorting unlockers, and a visual `.edt` / `.lnc` / `.dbc` Pre-Game Rules & Licensing Editor (including `sugardaddy.edt` visual table editor).
      - **Independent 21-Language In-Game Term Localization (`fm26save.game_localization`):** Decouples the **UI Interface Language (`TR` / `EN`)** from the **In-Game Terminology Language (`21` official `.ltc` languages from `languages.fmf`)**, allowing users to browse the UI in English while viewing player/staff attributes (`Finishing` $\rightarrow$ `Bitiricilik` / `Abschluss` / `Remate` / `決定力`), positions, and financial/contract terms in any of the 21 official FM languages.

---

## Documentation & Reverse-Engineering Reports (`docs/`)

Technical documentation and empirical reports live under [`docs/`](./docs). Reports are in **English** unless marked **(TR)** (Turkish):

| Document | Contents |
| :--- | :--- |
| **[`docs/FM_BAGIMLILIK_DERECESI_MESAJLARI_TUM_DILLER_VE_SARTLAR_TR.md`](./docs/FM_BAGIMLILIK_DERECESI_MESAJLARI_TUM_DILLER_VE_SARTLAR_TR.md)** (TR) | Complete reverse-engineering of Football Manager's **27 Addictiveness Rating / Play-Time messages (`GameDedicationFactor`, FourCC `'136 '` / `0x31333620`)** from `game_plugin.dll` (`VA 0x1801a4830..0x1801a4bda`), including exact second/day/hour/minute trigger thresholds (plus the hidden `6d 06h 06m` `6-6-6` Easter Egg) and all **567 localized strings across all 21 official `.ltc` languages** in `languages.fmf`. |
| **[`docs/FM_STUDIO_UI_REHBERI_TR.md`](./docs/FM_STUDIO_UI_REHBERI_TR.md)** (TR) | Complete architecture and user guide for **FM Studio (All-in-One Control Center UI)**: Pillar 1 (Save & Pre-Game DB Visualizer & Live Editor), Pillar 2 (Game Optimization Suite), Pillar 3 (`game_plugin.dll` 50-player limit patcher, 10+ named UI table sorting patches, 252 `StreamedTable` unlocker, `.edt`/`.lnc`/`.dbc` visual editor), and the decoupled **21-Language In-Game Term Localization Engine (`languages.fmf`)**. |
| **[`docs/FM27_ALL_REMAINING_FILES_FULL_DECOMPILATION_TR.md`](./docs/FM27_ALL_REMAINING_FILES_FULL_DECOMPILATION_TR.md)** (TR) | Complete reverse-engineering and binary schema reference for **all Category 2 (formerly untouched) files in FM27/FM26 (`100%` of the `1,283` files / `8.31 GB`)**: all `534` UnityFS `.bundle` archives across `24` categories (`764` CAB nodes), Unity Addressables `catalog.bin` (`29,020` keys) & `catalog_info.bin` (`37,582` keys) (`0x0DE38942` v2 `BinaryStorageBuffer`), `fm_Data/manifest.dat` (`1,239` × 25B MD5 records), `sianim` 3D match animation engine (`5,932` `CAT\x00` v38 clips, `545,744` bone sections, `557,440` tracks, `5,819` `STAB` clip names, `5,500` `.amd` motion-matching segments, `44` action schemas, `19` skeleton files), `7` Unity `SerializedFile v22` containers (`8,498` objects), `17` native PE64 binaries (`532,123` `.pdata` functions), and `lang_db.dat` (`401` Zstd frames / `229,555` localized rows × `25` languages). |
| **[`docs/FM27_PARTIAL_FILES_FULL_DECOMPILATION_TR.md`](./docs/FM27_PARTIAL_FILES_FULL_DECOMPILATION_TR.md)** (TR) | Complete reverse-engineering and binary schema reference for the **5 formerly partially-decompiled systems in FM27/FM26**: (1) `il2cpp.usym` + `GameAssembly.dll` (`121,695` C# methods mapped to exact RVAs & `.cs` line numbers + `--mode csharp-bodies` disassembler), (2) `game_plugin.dll` `.pdata` (`139,131` C++ functions) + `224` `ActionContributor` & `58` `SearchFilter` vtables, (3) `non_pl_hist_{index,id,dt}.dat` (`3,527,045` × 24-byte non-player career rows), (4) `summary.dat` (`96,171` × 25-byte club summaries), `lang_db_general.dat` (`401` Zstd frames), and `constants.fmf`, and (5) all `69` UnityFS v8 UI/Bindable bundles (`220` `TableFactory` classes, `2,102` `binding.*` column bindings, `592` `TableView` presets). |
| **[`docs/FM27_SCOUTING_PRIORITIES_SORTING_FIX_TR.md`](./docs/FM27_SCOUTING_PRIORITIES_SORTING_FIX_TR.md)** (TR) | Root-cause analysis and fix for **FM27 Scouting → Scout Priorities list not sortable**: the `ScoutPrioritiesBlock` UXML ships `StreamedTable.DisableSorting = 1`. Covers the SI.Bindable sorting pipeline reverse-engineered from IL2CPP (`MakeColumnHeader` → `OnHeaderClicked` → `SetSorting` → `ApplySorting` → `SortComparer`), the surgical UnityFS/LZ4 block patch, and risks. Patch tool: `python -m fm26save.ui_patches apply scout-priorities-sorting`. Raw research archive: [`docs/research/scouting_priorities_sorting/`](./docs/research/scouting_priorities_sorting/README.md). |
| **[`docs/FM27_SCOUTING_50_PLAYER_LIMIT_FIX_TR.md`](./docs/FM27_SCOUTING_50_PLAYER_LIMIT_FIX_TR.md)** (TR) | Root-cause analysis and fix for the **FM27 50-player scouting selection limit** in Player Database / Shortlist / Scouting tables: `EvaluateScoutPlayersAction` (`VA = 0x180FDE520` in `game_plugin.dll`) checks `cmp rcx, 0x198` (`51 * 8` bytes at `VA = 0x180FDEBD4`, raw offset `0x00FDDFD4`) and sets FourCC `'tmpa'` (*Too Many Players Action*) when 51+ eligible players are selected. Patch tool: `python -m fm26save.ui_patches apply scout-player-limit [--max-players 5000]`. |
| **[`docs/DECOMPILED_ENGINE_REHBERI_TR.md`](./docs/DECOMPILED_ENGINE_REHBERI_TR.md)** (TR) | Complete guide to regenerating the git-ignored `docs/decompiled_engine/` dump from any FM26 (IL2CPP v31) or FM27 (IL2CPP v39) installation, schema of all 11 generated files, and structure-only object model report generation. |
| **[`docs/object_model/FM26_OBJECT_MODEL.md`](./docs/object_model/FM26_OBJECT_MODEL.md)** & **[`docs/object_model/FM27_OBJECT_MODEL.md`](./docs/object_model/FM27_OBJECT_MODEL.md)** | Public, structure-only reference catalogs of all 63 `*Reference` native binding entities (1,341 FourCC property codes), 2,405 `editor.fmf` schema properties, 189 C# assemblies (24,185 types in FM26 / 23,607 in FM27), and 372 Unity Addressable UI bundles. |
| **[`docs/FM27_VS_FM26_COMPLETE_DIFFERENCES_AND_ALGORITHMS.md`](./docs/FM27_VS_FM26_COMPLETE_DIFFERENCES_AND_ALGORITHMS.md)** | Complete byte-level, mathematical, and algorithmic comparison between **FM27 (`v27.0.0+2486695`, DB `2700`)** and **FM26 (`DB 2620`)**: the new `Tactical Complexity` (`0..3`), `Tactical Effectiveness` (`0..100`), and `Training Contribution` engines, `4`-unit / `59`-session `training.fmf` overhaul, recalibrated `xG` (`26_8_4_34`) and Match Rating (`v26.4.29.8`) `90min Adjuster` tables, `QME` (`3,420` distributions), Portal news weights, `OOP` loan promises, licensing (`.lnc` removal), and the `+1`-byte `PersonBlockLayout` shift in `.fm` saves. |
| **[`docs/FM27_VS_FM26_COMPLETE_DIFFERENCES_AND_ALGORITHMS_TR.md`](./docs/FM27_VS_FM26_COMPLETE_DIFFERENCES_AND_ALGORITHMS_TR.md)** (TR) | Turkish edition of the FM27 vs FM26 algorithmic, engine, database and binary differences report. |
| **[`docs/FM_TUM_VERITABANI_ALANLARI_VE_PARAMETRE_ETKILERI_REHBERI_TR.md`](./docs/FM_TUM_VERITABANI_ALANLARI_VE_PARAMETRE_ETKILERI_REHBERI_TR.md)** (TR) | Field-by-field guide to all 28 save tables, the `.dat` container sections and the `editor.fmf` database schemas, with the in-game engine effect of each parameter. |
| **[`docs/GYR_BLACK_PANTHER_4231_REHBERI_TR.md`](./docs/GYR_BLACK_PANTHER_4231_REHBERI_TR.md)** (TR) | Position-by-position weighted attribute and player-profile guide for the *GYR – Black Panther 4-2-3-1* tactic (FM26 & FM27), scored with `fm26save.formulas`. |
| **[`docs/FM26_REVERSE_ENGINEERING_METHODOLOGY_AND_FILE_TREE.md`](./docs/FM26_REVERSE_ENGINEERING_METHODOLOGY_AND_FILE_TREE.md)** | Step-by-step reverse-engineering methodology (`\x02\x01fmf.` trailer directory & Zstd framing, `.jsb` binary opcodes, FourCC alignment, differential save analysis, `client_db.dat` 43-byte city record layout) and **complete annotated file trees** for the game installation directory, `.fm` save container, and library architecture. |
| **[`docs/FM26_INTERNAL_GAME_LOGICS_AND_MECHANICS.md`](./docs/FM26_INTERNAL_GAME_LOGICS_AND_MECHANICS.md)** | Deep-dive reference into **22 core internal simulation logics** extracted from the engine files: Youth Intake & Newgen Pipeline (`NYRt`, `Crcb`, `Cytv`, `Cyfb`, `HOYD`, Height-to-Jumping caps), AI Team Selection (`4` `TPS_*` × `40` `TSF_*` weights), Match Rating (`6.70` base & `52` action deltas), Weekly Training (`44` sessions & `62` item effects), Player Progression & Coaching Stars, `xG`/`Momentum`/`QME`, `OOP` 24-zone grid, Medical/Injuries (`136`), Sugar Daddy/Takeovers/Work Permits, and Dynamics/Mentoring. |
| **[`docs/FM26_REVERSE_ENGINEERING_SAVE_AND_GAME_FILES.md`](./docs/FM26_REVERSE_ENGINEERING_SAVE_AND_GAME_FILES.md)** | Complete specification of all decoded "unknown" save binary fields and empirical tables for all 12 reverse-engineered game installation systems. |
| **[`docs/FM26_ENGINE_FORMULAS_AND_CALCULATIONS.md`](./docs/FM26_ENGINE_FORMULAS_AND_CALCULATIONS.md)** | Exact mathematical formulations for Official `.fmf` Engine Models (`xG`, Match Rating `6.70` baseline, Momentum, `QME`, `OP*` attribute bitmasks & proximity grids, AI Team Selection weights) and Empirical/Heuristic Save Models (Role Suitability, `CA`/`PA` attribute weights, Transfer Value & Wage OLS). |
| **[`docs/FM26_TACTICAL_ROLES_AND_BREAKDOWNS.md`](./docs/FM26_TACTICAL_ROLES_AND_BREAKDOWNS.md)** | Complete 6-dimensional breakdown of all 50 In-Possession roles (`93` Role+Duty variants), 39 Out-Of-Possession (`OP*`) roles, Dual-Role combinations, Duties, and 11 Archetypes. |
| **[`docs/FM26_SAVE_DATABASE_SCHEMA_AND_81_SECTIONS.md`](./docs/FM26_SAVE_DATABASE_SCHEMA_AND_81_SECTIONS.md)** | Complete catalog of all 28 structured tables, their columns/types, and all 81 `.dat` / `.cmt` Zstandard sections inside an `.fm` save file. |

---

## Installation

```bash
pip install -e .
pip install -e ".[ui-patches]"   # + lz4: needed to write Unity UI bundle patches
pip install -e ".[research]"     # + lz4, capstone: IL2CPP disassembly research scripts
```

---

## Python API Quickstart

```python
from fm26save import (
    open_save,
    diff_saves,
    resolve_nation,
    extract_all_game_files_summary,
    extract_master_db_tables,
)

save_path = r"path/to/MyCareerSave.fm"

with open_save(save_path) as sv:
    print("In-Game Date:", sv.info.game_date, "| Build:", sv.info.build)

    # 1. Official Nation (251) & City (58,349) Name Resolution
    print("Nation 173 ->", resolve_nation(173, lang="en"))  # Turkiye
    print("City 8002  ->", sv.city_name(8002))              # Trabzon

    # 2. Enriched Staff Decoder (Resolved r4 Job Role + 26 Hidden block_40 Attributes)
    ts_staff = sv.staff_enriched(club_uid=1879)
    for st in ts_staff[:5]:
        print(st["name"], "->", st["role_en"], "| JPA/JPP/Physio (1-20):", st["coaching_and_scouting_20"])

    # 3. 6-Dimensional Tactical Role Breakdown (In-Possession, OP*, Dual-Role, Duty, Archetype)
    players = [p for p in sv.table("players") if p.ability]
    best_player = max(players, key=lambda p: p.ability.current)
    role_report = sv.player_role_breakdown(best_player, top_n_per_group=5)
    print("Top Dual Role (IP + OOP):", role_report["best_dual_role_combinations"][0])

    # 4. Enriched Player Relationships (Favoured Clubs/People, Languages, RCA, Shirt Number)
    ts_rels = sv.players_enriched_relations(club_uid=1879, limit=10)

    # 5. Starting XI, Substitutes & Set-Piece Lineup (tactics_man.dat)
    lineups = sv.tactics_lineup()

    # 6. Extra Container Sections (Hall of Fame, Board Takeovers, Shortlists, Contract Offers, News)
    hof = sv.hall_of_fame(limit=20)
    takeovers = sv.board_takeovers()
    shortlist = sv.shortlists(limit=50)
    offers = sv.contract_offers()

    # 7. Export Full Save to SQLite (.db), CSV, JSON, or JSONL
    sv.export_sqlite("career_export.db")

# 8. Extract Official Game Installation Files (All 12 Systems)
summary = extract_all_game_files_summary()
master_db = extract_master_db_tables(sample_limit=10)
```

---

## Command-Line Interface (CLI) Usage

```bash
# 1. Inspect save metadata and list all 81 Zstd container sections
fm-toolkit info "MyCareerSave.fm"

# 2. Run enriched unknown-field decoders (staff | contracts | facilities | relations | lineup)
fm-toolkit enriched "MyCareerSave.fm" --kind staff --club-uid 1879
fm-toolkit enriched "MyCareerSave.fm" --kind relations --club-uid 1879

# 3. Multi-dimensional tactical role & duty breakdown (In-Possession, OP*, Dual-Role, Archetypes)
fm-toolkit roles "MyCareerSave.fm" --player "Onuralp" --top 5
fm-toolkit roles --catalog

# 4. Extract any of the 12 Game Installation File Systems
#    (all | qme | momentum | oop_grid | xg | styles | schemas | master_db | edt | media | training | il2cpp | people_db | dbc_lnc | aux_fmfs | multi_version)
fm-toolkit game-files --system all
fm-toolkit game-files --system master_db
fm-toolkit game-files --system people_db
fm-toolkit game-files --system multi_version

# 5. Parse extra .dat/.cmt sections (hall_of_fame | takeovers | shortlists | offers | agents | news)
fm-toolkit extra "MyCareerSave.fm" --section takeovers
fm-toolkit extra "MyCareerSave.fm" --section shortlists --limit 20

# 6. Byte-diff two .fm save files across all 81 sections
fm-toolkit diff "career_before.fm" "career_after.fm"

# 7. Export a table to CSV/JSON/JSONL or the entire save to SQLite (.db)
fm-toolkit export "MyCareerSave.fm" --table players --out players.csv
fm-toolkit export "MyCareerSave.fm" --table sqlite --out full_save.db

# 8. Director of Football mode (dashboard | coaches | squad-fit | targets | hire-coach | serve)
fm-toolkit dof coaches "MyCareerSave.fm" --style gegenpress --min-ca 130 --top 10
fm-toolkit dof squad-fit "MyCareerSave.fm" --coach "Klopp"
fm-toolkit dof hire-coach "MyCareerSave.fm" --coach 123456 --years 3   # writes MyCareerSave_DoF.fm
fm-toolkit dof serve "MyCareerSave.fm" --port 8765                     # local web dashboard

# 9. Decompile game binaries & generate object model reports (dump | report | bindings | metadata | usym | tables | game-plugin | fmf-all | ui-bundles)
fm-toolkit decompile-binaries --mode bindings --entity PersonReference
fm-toolkit decompile-binaries --mode dump --out-dir docs/decompiled_engine   # git-ignored, regenerate locally
fm-toolkit decompile-binaries --mode report --out-dir docs/decompiled_engine # writes docs/object_model/<GAME>_OBJECT_MODEL.md

# 10. Unity UI bundle & game_plugin.dll patches (close the game first; a .bak backup is kept)
python -m fm26save.ui_patches list
python -m fm26save.ui_patches apply scout-priorities-sorting
python -m fm26save.ui_patches apply scout-player-limit --max-players 5000
python -m fm26save.ui_patches restore scout-priorities-sorting
python -m fm26save.ui_patches restore scout-player-limit

# 11. Launch All-in-One FM Studio Web Application (Save & Pre-Game DB Editor + Optimizer + Patcher + 21-Lang Terms)
python -m fm26save.cli studio --port 8780
python -m fm26save.cli studio "MyCareerSave.fm" --fm-dir "C:\Program Files (x86)\Steam\steamapps\common\Football Manager 27"
```

### Local Windows helper (`tools/`)

- [`tools/fm27_boost.py`](./tools/fm27_boost.py) / [`tools/FM27_Performans_Modu.bat`](./tools/FM27_Performans_Modu.bat): sets the running `fm.exe` to high priority, pins UI/render threads to P-cores on hybrid Intel CPUs (masks tuned for Core Ultra 7 155H) and shortens UI layer transition delays in the live process. Single-player, local machine only; review the CPU masks before using it on other hardware.
---

## License & Legal Disclaimer

- **License:** Distributed under the **[MIT License](./LICENSE)**. The 28-table core database reader layer in [`fm26save/_core/`](./fm26save/_core) is adapted and extended from **[`rhiever/fmsave` v0.6.0](https://github.com/rhiever/fmsave)** (MIT License).
- **Disclaimer:** This repository is an **unofficial open-source research, interoperability, and analytics toolkit** created for educational purposes. It is **not** affiliated with, endorsed by, or sponsored by **Sports Interactive** or **SEGA**. *Football Manager*, *Sports Interactive*, and *SEGA* are registered trademarks of their respective owners. No proprietary game binaries, assets, or save files are distributed in this repository.
