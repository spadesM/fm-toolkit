"""FM27 / FM26 Precision Data Engineering, Tactical Telemetry & Binary Modding Workstation UI.

Zero-emoji, non-AI-slop, high-density split-pane engineering interface built from scratch for:
1. All 28 Save Tables, 81+ Zstd Sections, Director of Football & Pre-Game `.dat`/`.fmf` Databases
2. Engine Optimization Suite (`boot.config` presets + individual manual keys, URP, Videos, `.edt`/`.lnc`/`.dbc`)
3. Binary & UI Bundle Patcher (Parametric `game_plugin.dll` Scouting & Squad Planner limits + 252 `StreamedTable` sorting unlockers)
4. Independent 21-Language In-Game Term Localization (`game_localization.py`).
"""

from __future__ import annotations

STUDIO_HTML_PAGE = r"""<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>FM26/27 // CORE ENGINEERING & MODDING WORKSTATION</title>
<style>
:root {
  --bg-0: #080a0e;
  --bg-1: #0c0f15;
  --bg-2: #11161f;
  --bg-3: #161d29;
  --bg-hover: #1b2433;
  --bg-active: #1f2b3d;
  --line-0: #1b2230;
  --line-1: #242f42;
  --line-2: #32415a;
  --txt-0: #ecf1f8;
  --txt-1: #a4b1c6;
  --txt-2: #68778f;
  --txt-3: #49566b;
  --sig-amber: #f59e0b;
  --sig-amber-dim: rgba(245, 158, 11, 0.14);
  --sig-cyan: #06b6d4;
  --sig-cyan-dim: rgba(6, 182, 212, 0.14);
  --sig-emerald: #10b981;
  --sig-emerald-dim: rgba(16, 185, 129, 0.14);
  --sig-crimson: #ef4444;
  --sig-crimson-dim: rgba(239, 68, 68, 0.15);
  --sig-ochre: #eab308;
  --font-sans: "Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  --font-mono: "JetBrains Mono", "Cascadia Mono", "Consolas", "SFMono-Regular", monospace;
}

* {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
}

html, body {
  width: 100vw;
  height: 100vh;
  overflow: hidden;
  background: var(--bg-0);
  color: var(--txt-0);
  font-family: var(--font-sans);
  font-size: 12px;
  line-height: 1.35;
  -webkit-font-smoothing: antialiased;
  user-select: none;
}

input, select, textarea, button {
  font-family: inherit;
  font-size: 11.5px;
  color: var(--txt-0);
}

::-webkit-scrollbar {
  width: 6px;
  height: 6px;
}
::-webkit-scrollbar-track {
  background: var(--bg-0);
}
::-webkit-scrollbar-thumb {
  background: var(--line-1);
}
::-webkit-scrollbar-thumb:hover {
  background: var(--line-2);
}

.mono, .num {
  font-family: var(--font-mono);
  font-variant-numeric: tabular-nums;
}

/* WORKSTATION SHELL */
.ws-shell {
  display: grid;
  grid-template-rows: 42px 34px calc(100vh - 100px) 24px;
  width: 100vw;
  height: 100vh;
}

/* TIER 1: TOP COMMAND DECK */
.ws-topdeck {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 10px;
  background: var(--bg-1);
  border-bottom: 1px solid var(--line-0);
  gap: 8px;
}

.brand-cluster {
  display: flex;
  align-items: center;
  gap: 8px;
  padding-right: 10px;
  border-right: 1px solid var(--line-0);
  height: 26px;
  flex-shrink: 0;
}

.brand-mark {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  font-family: var(--font-mono);
  font-weight: 700;
  font-size: 11.5px;
  letter-spacing: 0.06em;
  color: var(--txt-0);
}

.brand-mark svg {
  color: var(--sig-amber);
}

.build-tag {
  font-family: var(--font-mono);
  font-size: 10px;
  padding: 2px 5px;
  background: var(--bg-2);
  border: 1px solid var(--line-1);
  color: var(--sig-cyan);
}

.ctx-cluster {
  display: flex;
  align-items: center;
  gap: 6px;
  flex: 1;
  min-width: 0;
}

.ctx-field {
  display: flex;
  align-items: center;
  background: var(--bg-0);
  border: 1px solid var(--line-0);
  height: 26px;
  padding: 0 6px;
  gap: 5px;
}

.ctx-field:focus-within {
  border-color: var(--sig-amber);
}

.ctx-label {
  font-family: var(--font-mono);
  font-size: 9.5px;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: var(--txt-2);
  white-space: nowrap;
}

.ctx-select, .ctx-input {
  background: transparent;
  border: none;
  outline: none;
  color: var(--txt-0);
  font-size: 11px;
  height: 24px;
}

.ctx-select option {
  background: var(--bg-1);
  color: var(--txt-0);
}

.omni-box {
  position: relative;
  display: flex;
  align-items: center;
  background: var(--bg-0);
  border: 1px solid var(--line-1);
  height: 26px;
  padding: 0 7px;
  width: 210px;
  gap: 5px;
}

.omni-box:focus-within {
  border-color: var(--sig-cyan);
  width: 260px;
}

.omni-kbd {
  font-family: var(--font-mono);
  font-size: 9px;
  color: var(--txt-2);
  border: 1px solid var(--line-0);
  padding: 0 3px;
}

.action-cluster {
  display: flex;
  align-items: center;
  gap: 6px;
  flex-shrink: 0;
}

.dirty-pill {
  display: inline-flex;
  align-items: center;
  gap: 5px;
  height: 26px;
  padding: 0 8px;
  font-family: var(--font-mono);
  font-size: 10.5px;
  background: var(--bg-2);
  border: 1px solid var(--line-1);
  color: var(--txt-1);
}

.dirty-pill.has-edits {
  background: var(--sig-amber-dim);
  border-color: var(--sig-amber);
  color: var(--sig-amber);
}

/* BUTTONS */
.btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 5px;
  height: 26px;
  padding: 0 9px;
  background: var(--bg-2);
  border: 1px solid var(--line-1);
  color: var(--txt-0);
  font-family: var(--font-mono);
  font-size: 10.5px;
  font-weight: 600;
  letter-spacing: 0.03em;
  cursor: pointer;
  white-space: nowrap;
  transition: background 80ms, border-color 80ms;
}

.btn:hover {
  background: var(--bg-hover);
  border-color: var(--line-2);
}

.btn:active {
  transform: translateY(1px);
}

.btn-amber {
  background: rgba(245, 158, 11, 0.18);
  border-color: var(--sig-amber);
  color: #fbbf24;
}
.btn-amber:hover {
  background: rgba(245, 158, 11, 0.28);
}

.btn-emerald {
  background: rgba(16, 185, 129, 0.18);
  border-color: var(--sig-emerald);
  color: #34d399;
}
.btn-emerald:hover {
  background: rgba(16, 185, 129, 0.28);
}

.btn-cyan {
  background: rgba(6, 182, 212, 0.16);
  border-color: var(--sig-cyan);
  color: #22d3ee;
}
.btn-cyan:hover {
  background: rgba(6, 182, 212, 0.26);
}

.btn-crimson {
  background: rgba(239, 68, 68, 0.16);
  border-color: var(--sig-crimson);
  color: #f87171;
}
.btn-crimson:hover {
  background: rgba(239, 68, 68, 0.26);
}

.btn-xs {
  height: 21px;
  padding: 0 6px;
  font-size: 10px;
}

/* TIER 2: MODULE RIBBON */
.ws-ribbon {
  display: flex;
  align-items: stretch;
  background: var(--bg-0);
  border-bottom: 1px solid var(--line-0);
  overflow-x: auto;
}

.mod-tab {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  padding: 0 13px;
  background: transparent;
  border: none;
  border-right: 1px solid var(--line-0);
  color: var(--txt-1);
  font-family: var(--font-mono);
  font-size: 11px;
  font-weight: 600;
  letter-spacing: 0.03em;
  cursor: pointer;
  position: relative;
  white-space: nowrap;
}

.mod-tab:hover {
  background: var(--bg-2);
  color: var(--txt-0);
}

.mod-tab.active {
  background: var(--bg-2);
  color: var(--txt-0);
}

.mod-tab.active::after {
  content: "";
  position: absolute;
  left: 0;
  right: 0;
  bottom: 0;
  height: 2px;
  background: var(--sig-amber);
}

.mod-idx {
  color: var(--txt-2);
  font-size: 9.5px;
}

.mod-tab.active .mod-idx {
  color: var(--sig-amber);
}

.mod-cnt {
  font-size: 9.5px;
  padding: 1px 4px;
  background: var(--bg-1);
  border: 1px solid var(--line-0);
  color: var(--txt-2);
}

.mod-tab.active .mod-cnt {
  border-color: var(--line-2);
  color: var(--sig-cyan);
}

/* TIER 3: MAIN SPLIT WORKSPACE */
.ws-stage {
  position: relative;
  width: 100%;
  height: 100%;
  overflow: hidden;
  background: var(--bg-0);
}

.mod-view {
  display: none;
  width: 100%;
  height: 100%;
}

.mod-view.active {
  display: grid;
}

.split-2col {
  grid-template-columns: 470px 1fr;
}

.split-2col-wide {
  grid-template-columns: 520px 1fr;
}

/* LEFT PANE: FILTER & HIGH-DENSITY DATA GRID */
.pane-left {
  display: flex;
  flex-direction: column;
  height: 100%;
  border-right: 1px solid var(--line-0);
  background: var(--bg-1);
  overflow: hidden;
}

.filter-strip {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 5px;
  padding: 6px 8px;
  background: var(--bg-1);
  border-bottom: 1px solid var(--line-0);
}

.f-input, .f-select {
  height: 25px;
  padding: 0 6px;
  background: var(--bg-0);
  border: 1px solid var(--line-0);
  color: var(--txt-0);
  outline: none;
  font-size: 11px;
}

.f-input:focus, .f-select:focus {
  border-color: var(--sig-amber);
}

.grid-meta-bar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 4px 8px;
  background: var(--bg-0);
  border-bottom: 1px solid var(--line-0);
  font-family: var(--font-mono);
  font-size: 10px;
  color: var(--txt-2);
}

.grid-scroll {
  flex: 1;
  overflow-y: auto;
  overflow-x: hidden;
}

table.data-grid {
  width: 100%;
  border-collapse: collapse;
  table-layout: fixed;
}

table.data-grid thead th {
  position: sticky;
  top: 0;
  z-index: 2;
  background: var(--bg-2);
  border-bottom: 1px solid var(--line-1);
  padding: 5px 6px;
  text-align: left;
  font-family: var(--font-mono);
  font-size: 9.5px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.04em;
  color: var(--txt-2);
  cursor: pointer;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

table.data-grid thead th:hover {
  color: var(--txt-0);
}

table.data-grid tbody tr {
  height: 27px;
  border-bottom: 1px solid rgba(27, 34, 48, 0.65);
  cursor: pointer;
}

table.data-grid tbody tr:hover {
  background: var(--bg-hover);
}

table.data-grid tbody tr.selected {
  background: var(--bg-active);
}

table.data-grid tbody tr.selected td:first-child {
  box-shadow: inset 3px 0 0 var(--sig-amber);
}

table.data-grid td {
  padding: 0 6px;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
  font-size: 11.5px;
}

/* RIGHT PANE: DEEP INSPECTOR & GRANULAR EDITOR */
.pane-right {
  display: flex;
  flex-direction: column;
  height: 100%;
  background: var(--bg-0);
  overflow: hidden;
}

.insp-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 8px 12px;
  background: var(--bg-1);
  border-bottom: 1px solid var(--line-0);
  gap: 10px;
  flex-shrink: 0;
}

.insp-title-block {
  display: flex;
  flex-direction: column;
  gap: 2px;
  min-width: 0;
}

.insp-title-row {
  display: flex;
  align-items: center;
  gap: 8px;
}

.insp-name {
  font-size: 15px;
  font-weight: 700;
  color: var(--txt-0);
  letter-spacing: -0.01em;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.insp-sub {
  display: flex;
  align-items: center;
  gap: 8px;
  font-family: var(--font-mono);
  font-size: 10.5px;
  color: var(--txt-1);
  flex-wrap: wrap;
}

.insp-kpis {
  display: flex;
  align-items: center;
  gap: 6px;
  flex-shrink: 0;
}

.kpi-cell {
  display: flex;
  flex-direction: column;
  padding: 3px 8px;
  background: var(--bg-0);
  border: 1px solid var(--line-0);
  min-width: 68px;
}

.kpi-lbl {
  font-family: var(--font-mono);
  font-size: 9px;
  text-transform: uppercase;
  color: var(--txt-2);
}

.kpi-val {
  font-family: var(--font-mono);
  font-size: 12.5px;
  font-weight: 700;
  color: var(--txt-0);
}

/* SUB-TABS */
.subtab-bar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  background: var(--bg-1);
  border-bottom: 1px solid var(--line-0);
  padding: 0 10px;
  height: 30px;
  flex-shrink: 0;
}

.subtab-group {
  display: flex;
  align-items: stretch;
  height: 100%;
}

.subtab-btn {
  display: inline-flex;
  align-items: center;
  gap: 5px;
  padding: 0 11px;
  background: transparent;
  border: none;
  border-right: 1px solid var(--line-0);
  color: var(--txt-1);
  font-family: var(--font-mono);
  font-size: 10.5px;
  font-weight: 600;
  cursor: pointer;
  position: relative;
}

.subtab-btn:hover {
  color: var(--txt-0);
  background: var(--bg-2);
}

.subtab-btn.active {
  color: var(--sig-amber);
  background: var(--bg-0);
}

.subtab-btn.active::after {
  content: "";
  position: absolute;
  left: 0;
  right: 0;
  top: 0;
  height: 2px;
  background: var(--sig-amber);
}

.insp-body {
  flex: 1;
  overflow-y: auto;
  padding: 10px 12px;
}

/* TECHNICAL PANELS & MATRICES */
.tech-grid-4 {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 8px;
}

.tech-grid-3 {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 8px;
}

.tech-grid-2 {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 8px;
}

.panel-box {
  background: var(--bg-1);
  border: 1px solid var(--line-0);
  display: flex;
  flex-direction: column;
}

.panel-head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 5px 8px;
  background: var(--bg-2);
  border-bottom: 1px solid var(--line-0);
  font-family: var(--font-mono);
  font-size: 10px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: var(--txt-1);
}

.panel-content {
  padding: 6px 8px;
}

/* ATTRIBUTE ROWS */
.attr-row {
  display: grid;
  grid-template-columns: 1fr auto 46px;
  align-items: center;
  gap: 5px;
  height: 23px;
  border-bottom: 1px solid rgba(27, 34, 48, 0.5);
  padding: 0 2px;
}

.attr-row:last-child {
  border-bottom: none;
}

.attr-row:hover {
  background: var(--bg-hover);
}

.attr-name {
  font-size: 11px;
  color: var(--txt-0);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.attr-badges {
  display: inline-flex;
  align-items: center;
  gap: 3px;
}

.tag-0ca {
  font-family: var(--font-mono);
  font-size: 8.5px;
  padding: 0 3px;
  background: var(--sig-cyan-dim);
  border: 1px solid rgba(6, 182, 212, 0.4);
  color: var(--sig-cyan);
}

.tag-w {
  font-family: var(--font-mono);
  font-size: 8.5px;
  padding: 0 3px;
  background: var(--bg-0);
  border: 1px solid var(--line-1);
  color: var(--txt-2);
}

.tag-w.high {
  border-color: rgba(245, 158, 11, 0.45);
  color: var(--sig-amber);
}

.attr-input {
  width: 46px;
  height: 19px;
  text-align: right;
  padding: 0 4px;
  font-family: var(--font-mono);
  font-size: 11px;
  font-weight: 700;
  background: var(--bg-0);
  border: 1px solid var(--line-1);
  outline: none;
}

.attr-input:focus {
  border-color: var(--sig-amber);
}

.val-elite { color: #34d399; border-color: rgba(16, 185, 129, 0.45); }
.val-good  { color: #fbbf24; border-color: rgba(245, 158, 11, 0.4); }
.val-avg   { color: #94a3b8; }
.val-low   { color: #f87171; }

/* FORM FIELD GRID */
.field-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(175px, 1fr));
  gap: 7px;
}

.f-cell {
  display: flex;
  flex-direction: column;
  gap: 3px;
  background: var(--bg-0);
  border: 1px solid var(--line-0);
  padding: 5px 7px;
}

.f-cell:focus-within {
  border-color: var(--sig-amber);
}

.f-lbl {
  display: flex;
  align-items: center;
  justify-content: space-between;
  font-family: var(--font-mono);
  font-size: 9.5px;
  color: var(--txt-2);
  text-transform: uppercase;
}

.f-ctrl {
  background: transparent;
  border: none;
  outline: none;
  font-family: var(--font-mono);
  font-size: 12px;
  font-weight: 600;
  color: var(--txt-0);
  width: 100%;
}

.f-ctrl option {
  background: var(--bg-1);
  color: var(--txt-0);
}

/* BADGES */
.badge {
  display: inline-flex;
  align-items: center;
  padding: 1px 5px;
  font-family: var(--font-mono);
  font-size: 9.5px;
  font-weight: 600;
  border: 1px solid var(--line-1);
  background: var(--bg-2);
  color: var(--txt-1);
}

.badge-amber { background: var(--sig-amber-dim); border-color: var(--sig-amber); color: #fbbf24; }
.badge-cyan { background: var(--sig-cyan-dim); border-color: var(--sig-cyan); color: #22d3ee; }
.badge-emerald { background: var(--sig-emerald-dim); border-color: var(--sig-emerald); color: #34d399; }
.badge-crimson { background: var(--sig-crimson-dim); border-color: var(--sig-crimson); color: #f87171; }

/* BITMATRIX 64-BIT */
.bit-grid-64 {
  display: grid;
  grid-template-columns: repeat(16, 1fr);
  gap: 3px;
}

.bit-cell {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  height: 28px;
  background: var(--bg-0);
  border: 1px solid var(--line-0);
  font-family: var(--font-mono);
  font-size: 9.5px;
  cursor: pointer;
  color: var(--txt-2);
}

.bit-cell.on {
  background: var(--sig-amber-dim);
  border-color: var(--sig-amber);
  color: #fbbf24;
  font-weight: 700;
}

/* STATUS BAR */
.ws-statusbar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 10px;
  background: var(--bg-1);
  border-top: 1px solid var(--line-0);
  font-family: var(--font-mono);
  font-size: 10px;
  color: var(--txt-2);
}

.status-left, .status-right {
  display: flex;
  align-items: center;
  gap: 12px;
}

.led {
  display: inline-block;
  width: 6px;
  height: 6px;
  background: var(--sig-emerald);
}

.led.busy {
  background: var(--sig-amber);
}

/* TOAST TELEMETRY */
#ws-toast {
  position: fixed;
  bottom: 32px;
  right: 14px;
  z-index: 9999;
  display: none;
  align-items: center;
  gap: 8px;
  padding: 8px 12px;
  background: var(--bg-2);
  border: 1px solid var(--sig-amber);
  font-family: var(--font-mono);
  font-size: 11px;
  color: var(--txt-0);
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.65);
}
</style>
</head>
<body>
<div class="ws-shell">
  <!-- TIER 1: TOP COMMAND DECK -->
  <header class="ws-topdeck">
    <div class="brand-cluster">
      <span class="brand-mark">
        <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
          <polygon points="12 2 2 7 12 12 22 7 12 2"></polygon>
          <polyline points="2 17 12 22 22 17"></polyline>
          <polyline points="2 12 12 17 22 12"></polyline>
        </svg>
        FM26/27 // STUDIO
      </span>
      <span id="hdr-build-tag" class="build-tag">INIT...</span>
    </div>

    <div class="ctx-cluster">
      <div class="ctx-field" title="Active .fm Career Save File">
        <span class="ctx-label" data-i18n="lbl_save">SAVE</span>
        <select id="ctx-save-select" class="ctx-select" style="max-width:210px;" onchange="WS.switchSave(this.value)"></select>
      </div>

      <div class="ctx-field" title="In-Game Career Date (YYYY-MM-DD)">
        <span class="ctx-label" data-i18n="lbl_date">DATE</span>
        <input id="ctx-game-date" type="text" class="ctx-input mono" style="width:82px;" placeholder="YYYY-MM-DD" onchange="WS.stageGlobal('game_date', this.value)">
      </div>

      <div class="ctx-field" title="Active Football Manager Installation Directory">
        <span class="ctx-label">FM DIR</span>
        <select id="ctx-fmdir-select" class="ctx-select" style="max-width:140px;" onchange="WS.switchFmDir(this.value)"></select>
      </div>

      <div class="omni-box">
        <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
          <circle cx="11" cy="11" r="8"></circle>
          <line x1="21" y1="21" x2="16.65" y2="16.65"></line>
        </svg>
        <input id="omni-search-input" type="text" class="ctx-input" style="width:100%;" placeholder="Omni-Search UID / Name..." oninput="WS.onOmniInput(this.value)">
        <span class="omni-kbd">Ctrl+K</span>
      </div>

      <div class="ctx-field" title="Independent In-Game Football Terms Localization (.ltc 21 Languages)">
        <span class="ctx-label" data-i18n="lbl_terms_lang">TERMS (.LTC)</span>
        <select id="ctx-term-lang" class="ctx-select mono" onchange="WS.switchGameTermsLang(this.value)"></select>
      </div>

      <div class="ctx-field" title="Workstation UI Interface Language">
        <span class="ctx-label">UI</span>
        <select id="ctx-ui-lang" class="ctx-select mono" onchange="WS.switchUiLang(this.value)">
          <option value="tr">TR</option>
          <option value="en">EN</option>
        </select>
      </div>
    </div>

    <div class="action-cluster">
      <div id="dirty-indicator" class="dirty-pill">
        <span id="dirty-count" class="mono">0</span>
        <span data-i18n="lbl_pending">PENDING</span>
      </div>
      <button class="btn" onclick="WS.resetPendingEdits()" data-i18n="btn_reset">RESET</button>
      <button class="btn btn-amber" onclick="WS.commitSaveEdits()">
        <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
          <path d="M19 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11l5 5v11a2 2 0 0 1-2 2z"></path>
          <polyline points="17 21 17 13 7 13 7 21"></polyline>
          <polyline points="7 3 7 8 15 8"></polyline>
        </svg>
        <span data-i18n="btn_commit">COMMIT TO .FM</span>
      </button>
    </div>
  </header>

  <!-- TIER 2: HORIZONTAL WORKSTATION MODULE RIBBON -->
  <nav class="ws-ribbon">
    <button class="mod-tab active" data-mod="players" onclick="WS.switchModule('players')">
      <span class="mod-idx">01</span>
      <span data-i18n="mod_players">PLAYERS & ROLES</span>
      <span id="cnt-players" class="mod-cnt mono">0</span>
    </button>
    <button class="mod-tab" data-mod="staff" onclick="WS.switchModule('staff')">
      <span class="mod-idx">02</span>
      <span data-i18n="mod_staff">STAFF, COACH STARS & DoF</span>
      <span id="cnt-staff" class="mod-cnt mono">0</span>
    </button>
    <button class="mod-tab" data-mod="clubs" onclick="WS.switchModule('clubs')">
      <span class="mod-idx">03</span>
      <span data-i18n="mod_clubs">CLUBS, FINANCES & STADIUMS</span>
      <span id="cnt-clubs" class="mod-cnt mono">0</span>
    </button>
    <button class="mod-tab" data-mod="tactics" onclick="WS.switchModule('tactics')">
      <span class="mod-idx">04</span>
      <span data-i18n="mod_tactics">TACTICS, LINEUP & LEAGUES</span>
      <span class="mod-cnt mono">LIVE</span>
    </button>
    <button class="mod-tab" data-mod="tables" onclick="WS.switchModule('tables')">
      <span class="mod-idx">05</span>
      <span data-i18n="mod_tables">28-TABLE, 81-SECTION & PRE-GAME DB</span>
      <span id="cnt-sections" class="mod-cnt mono">28+81</span>
    </button>
    <button class="mod-tab" data-mod="optimizer" onclick="WS.switchModule('optimizer')">
      <span class="mod-idx">06</span>
      <span data-i18n="mod_optimizer">ENGINE OPTIMIZER & RULES (.EDT/.LNC)</span>
      <span class="mod-cnt mono">CFG</span>
    </button>
    <button class="mod-tab" data-mod="patches" onclick="WS.switchModule('patches')">
      <span class="mod-idx">07</span>
      <span data-i18n="mod_patches">BINARY (DLL) & UI BUNDLE PATCHER</span>
      <span id="cnt-patches" class="mod-cnt mono">DLL+252</span>
    </button>
  </nav>

  <!-- TIER 3: MAIN SPLIT WORKSPACE -->
  <main class="ws-stage">
    <!-- MODULE 01: PLAYERS & ROLES -->
    <section id="mod-players" class="mod-view split-2col active">
      <div class="pane-left">
        <div class="filter-strip">
          <input id="pf-q" type="text" class="f-input" style="flex:1;min-width:120px;" placeholder="Name / UID / Nation..." oninput="WS.debouncePlayers()">
          <select id="pf-pos" class="f-select mono" style="width:68px;" onchange="WS.loadPlayers()">
            <option value="">POS:ALL</option>
            <option value="GK">GK</option><option value="DC">DC</option><option value="DL">DL</option><option value="DR">DR</option>
            <option value="WBL">WBL</option><option value="WBR">WBR</option><option value="DM">DM</option><option value="MC">MC</option>
            <option value="ML">ML</option><option value="MR">MR</option><option value="AMC">AMC</option><option value="AML">AML</option>
            <option value="AMR">AMR</option><option value="ST">ST</option>
          </select>
          <input id="pf-club" type="text" class="f-input" style="width:105px;" placeholder="Club / UID..." oninput="WS.debouncePlayers()">
          <button class="btn btn-xs btn-cyan" onclick="WS.filterManagedClubPlayers()" title="Filter Managed Club Squad">MY CLUB</button>
        </div>
        <div class="filter-strip" style="padding-top:0;">
          <span class="ctx-label">MIN CA</span>
          <input id="pf-minca" type="number" class="f-input mono" style="width:52px;" value="0" min="0" max="200" onchange="WS.loadPlayers()">
          <span class="ctx-label">MAX AGE</span>
          <input id="pf-maxage" type="number" class="f-input mono" style="width:48px;" value="99" min="14" max="99" onchange="WS.loadPlayers()">
          <span class="ctx-label">SORT</span>
          <select id="pf-sort" class="f-select mono" style="width:82px;" onchange="WS.loadPlayers()">
            <option value="ca">CA DESC</option>
            <option value="pa">PA DESC</option>
            <option value="value">VALUE</option>
            <option value="wage">WAGE</option>
            <option value="age">AGE ASC</option>
            <option value="current_rep">REP DESC</option>
          </select>
          <select id="pf-limit" class="f-select mono" style="width:68px;" onchange="WS.loadPlayers()">
            <option value="100">100</option>
            <option value="250" selected>250</option>
            <option value="500">500</option>
            <option value="1500">1500</option>
          </select>
        </div>
        <div class="grid-meta-bar">
          <span id="players-grid-meta">0 MATCHED</span>
          <span>UP/DOWN KEYS TO NAVIGATE</span>
        </div>
        <div class="grid-scroll">
          <table class="data-grid">
            <thead>
              <tr>
                <th style="width:145px;">PLAYER</th>
                <th style="width:44px;">POS</th>
                <th style="width:32px;">AGE</th>
                <th style="width:95px;">CLUB</th>
                <th style="width:58px;">CA / PA</th>
                <th style="width:68px;text-align:right;">VALUE</th>
              </tr>
            </thead>
            <tbody id="players-tbody"></tbody>
          </table>
        </div>
      </div>

      <div id="player-inspector" class="pane-right">
        <div style="padding:24px;color:var(--txt-2);font-family:var(--font-mono);">SELECT A PLAYER RECORD FROM THE LEFT DATA GRID...</div>
      </div>
    </section>

    <!-- MODULE 02: STAFF, COACH STARS & DoF -->
    <section id="mod-staff" class="mod-view split-2col">
      <div class="pane-left">
        <div class="filter-strip">
          <button id="btn-mode-staff" class="btn btn-xs btn-amber" onclick="WS.setStaffMode('staff')">STAFF INSPECTOR</button>
          <button id="btn-mode-dof" class="btn btn-xs" onclick="WS.setStaffMode('dof')">DoF RECRUITMENT ENGINE</button>
        </div>
        <div id="staff-filter-bar" class="filter-strip" style="padding-top:0;">
          <input id="sf-q" type="text" class="f-input" style="flex:1;" placeholder="Staff Name / Club / UID..." oninput="WS.debounceStaff()">
          <select id="sf-role" class="f-select mono" style="width:130px;" onchange="WS.loadStaff()">
            <option value="">ALL ROLES</option>
          </select>
          <select id="sf-limit" class="f-select mono" style="width:66px;" onchange="WS.loadStaff()">
            <option value="150">150</option>
            <option value="350" selected>350</option>
            <option value="1000">1000</option>
          </select>
        </div>
        <div class="grid-meta-bar">
          <span id="staff-grid-meta">0 STAFF</span>
          <span>CA / PA SORTED</span>
        </div>
        <div class="grid-scroll">
          <table class="data-grid">
            <thead>
              <tr>
                <th style="width:150px;">NAME</th>
                <th style="width:110px;">ROLE</th>
                <th style="width:105px;">CLUB</th>
                <th style="width:65px;">CA / PA</th>
              </tr>
            </thead>
            <tbody id="staff-tbody"></tbody>
          </table>
        </div>
      </div>
      <div id="staff-inspector" class="pane-right"></div>
    </section>

    <!-- MODULE 03: CLUBS, FINANCES & STADIUMS -->
    <section id="mod-clubs" class="mod-view split-2col">
      <div class="pane-left">
        <div class="filter-strip">
          <button id="btn-c-mode-clubs" class="btn btn-xs btn-amber" onclick="WS.setClubPaneMode('clubs')">CLUBS & FINANCES</button>
          <button id="btn-c-mode-stadiums" class="btn btn-xs" onclick="WS.setClubPaneMode('stadiums')">STADIUMS (30,773)</button>
          <button class="btn btn-xs btn-cyan" onclick="WS.selectManagedClub()">MY CLUB</button>
        </div>
        <div class="filter-strip" style="padding-top:0;">
          <input id="cf-q" type="text" class="f-input" style="flex:1;" placeholder="Search Club or Stadium..." oninput="WS.debounceClubsOrStadiums()">
          <select id="cf-sort" class="f-select mono" style="width:115px;" onchange="WS.loadClubsOrStadiums()">
            <option value="reputation">REPUTATION</option>
            <option value="balance">BALANCE</option>
            <option value="transfer_budget">TRANSFER BDG</option>
            <option value="wage_budget">WAGE BDG</option>
            <option value="stadium_capacity">CAPACITY</option>
          </select>
        </div>
        <div class="grid-meta-bar">
          <span id="clubs-grid-meta">0 RECORDS</span>
          <span>CLICK TO INSPECT</span>
        </div>
        <div class="grid-scroll">
          <table class="data-grid">
            <thead id="clubs-thead">
              <tr>
                <th style="width:160px;">CLUB</th>
                <th style="width:75px;">NATION</th>
                <th style="width:52px;">REP</th>
                <th style="width:85px;text-align:right;">BALANCE</th>
                <th style="width:85px;text-align:right;">TR. BUDGET</th>
              </tr>
            </thead>
            <tbody id="clubs-tbody"></tbody>
          </table>
        </div>
      </div>
      <div id="club-inspector" class="pane-right"></div>
    </section>

    <!-- MODULE 04: TACTICS, LINEUP, TRAINING & COMPETITIONS -->
    <section id="mod-tactics" class="mod-view split-2col-wide">
      <div class="pane-left">
        <div class="filter-strip">
          <button class="btn btn-xs btn-amber" id="tmode-tactics" onclick="WS.loadTacticsSub('tactics')">TACTICS & XI</button>
          <button class="btn btn-xs" id="tmode-standings" onclick="WS.loadTacticsSub('standings')">LEAGUE TABLES</button>
          <button class="btn btn-xs" id="tmode-fixtures" onclick="WS.loadTacticsSub('fixtures')">FIXTURES</button>
          <button class="btn btn-xs" id="tmode-training" onclick="WS.loadTacticsSub('training')">TRAINING & MENTOR</button>
          <button class="btn btn-xs" id="tmode-rules" onclick="WS.loadTacticsSub('rules')">RULES & WINDOWS</button>
        </div>
        <div class="filter-strip" style="padding-top:0;">
          <input id="tf-q" type="text" class="f-input" style="flex:1;" placeholder="Filter rows..." oninput="WS.debounceTacticsGrid()">
          <button class="btn btn-xs" onclick="WS.reloadTacticsSub()">REFRESH</button>
        </div>
        <div class="grid-meta-bar">
          <span id="tactics-grid-meta">READY</span>
          <span id="tactics-sub-label" class="mono">TACTICS</span>
        </div>
        <div class="grid-scroll">
          <table class="data-grid">
            <thead id="tactics-thead"></thead>
            <tbody id="tactics-tbody"></tbody>
          </table>
        </div>
      </div>
      <div id="tactics-inspector" class="pane-right"></div>
    </section>

    <!-- MODULE 05: 28-TABLE, 81-SECTION BINARY LAB & PRE-GAME DB -->
    <section id="mod-tables" class="mod-view split-2col-wide">
      <div class="pane-left">
        <div class="filter-strip">
          <button class="btn btn-xs btn-amber" id="bmode-tables" onclick="WS.setBinaryLabMode('tables')">28 TABLES + EXTRA</button>
          <button class="btn btn-xs" id="bmode-sections" onclick="WS.setBinaryLabMode('sections')">81+ ZSTD SECTIONS</button>
          <button class="btn btn-xs" id="bmode-pregame" onclick="WS.setBinaryLabMode('pregame')">PRE-GAME .DAT & FORMULAS</button>
        </div>
        <div id="blab-table-bar" class="filter-strip" style="padding-top:0;">
          <select id="blab-table-select" class="f-select mono" style="width:175px;" onchange="WS.loadSelectedRawTable()"></select>
          <input id="blab-q" type="text" class="f-input" style="flex:1;" placeholder="Search JSON / UID / Text..." oninput="WS.debounceRawTable()">
        </div>
        <div class="grid-meta-bar">
          <span id="blab-grid-meta">0 ROWS</span>
          <span class="mono">BINARY / RECORD LAB</span>
        </div>
        <div class="grid-scroll">
          <table class="data-grid">
            <thead id="blab-thead"></thead>
            <tbody id="blab-tbody"></tbody>
          </table>
        </div>
      </div>
      <div id="blab-inspector" class="pane-right"></div>
    </section>

    <!-- MODULE 06: ENGINE OPTIMIZER & RULES (.EDT / .LNC / .DBC) -->
    <section id="mod-optimizer" class="mod-view" style="grid-template-columns: 1fr;">
      <div id="optimizer-workspace" class="pane-right" style="border:none;"></div>
    </section>

    <!-- MODULE 07: BINARY (DLL) & UI BUNDLE PATCHER -->
    <section id="mod-patches" class="mod-view" style="grid-template-columns: 1fr;">
      <div id="patches-workspace" class="pane-right" style="border:none;"></div>
    </section>
  </main>

  <!-- TIER 4: BOTTOM STATUS TELEMETRY BAR -->
  <footer class="ws-statusbar">
    <div class="status-left">
      <span><i id="status-led" class="led"></i> <span id="status-msg">WORKSTATION READY</span></span>
      <span id="status-save-path" class="mono" style="color:var(--txt-3);"></span>
    </div>
    <div class="status-right">
      <span id="status-terms-active" class="mono">TERMS: TURKISH (.LTC)</span>
      <span class="mono">IN-PLACE ZSTD/TAD ENGINE v27.0</span>
    </div>
  </footer>
</div>

<div id="ws-toast"></div>
<script>
const UI_I18N = {
  tr: {
    lbl_save: "KAYIT (.FM)",
    lbl_date: "TARİH",
    lbl_terms_lang: "TERİM DİLİ (.LTC)",
    lbl_pending: "BEKLEYEN DEĞİŞİKLİK",
    btn_reset: "SIFIRLA",
    btn_commit: ".FM KAYDINA İŞLE",
    mod_players: "OYUNCULAR & ROL ANALİZİ",
    mod_staff: "TEKNİK EKİP, ANTRENÖR YILDIZI & DoF",
    mod_clubs: "KULÜPLER, FİNANS & STADYUMLAR",
    mod_tactics: "TAKTİK, İLK 11 & LİG/FİKSTÜR",
    mod_tables: "28 TABLO, 81 BÖLÜM & PRE-GAME DB",
    mod_optimizer: "MOTOR OPTİMİZASYONU & KURALLAR (.EDT/.LNC)",
    mod_patches: "İKİLİ (DLL) & UI BUNDLE YAMALAYICI",
  },
  en: {
    lbl_save: "SAVE (.FM)",
    lbl_date: "DATE",
    lbl_terms_lang: "TERMS (.LTC)",
    lbl_pending: "PENDING EDITS",
    btn_reset: "RESET",
    btn_commit: "COMMIT TO .FM",
    mod_players: "PLAYERS & ROLES",
    mod_staff: "STAFF, COACH STARS & DoF",
    mod_clubs: "CLUBS, FINANCES & STADIUMS",
    mod_tactics: "TACTICS, LINEUP & LEAGUES",
    mod_tables: "28-TABLE, 81-SECTION & PRE-GAME DB",
    mod_optimizer: "ENGINE OPTIMIZER & RULES (.EDT/.LNC)",
    mod_patches: "BINARY (DLL) & UI BUNDLE PATCHER",
  }
};

const ATTR_GROUPS = {
  technical: [
    "corners", "crossing", "dribbling", "finishing", "first_touch", "free_kicks",
    "heading", "long_shots", "long_throws", "marking", "passing", "penalty_taking",
    "tackling", "technique"
  ],
  mental: [
    "aggression", "anticipation", "bravery", "composure", "concentration", "decisions",
    "determination", "flair", "leadership", "off_the_ball", "positioning", "teamwork",
    "vision", "work_rate"
  ],
  physical: [
    "acceleration", "agility", "balance", "jumping_reach", "natural_fitness",
    "pace", "stamina", "strength"
  ],
  goalkeeping: [
    "aerial_reach", "command_of_area", "communication", "eccentricity", "handling",
    "kicking", "one_on_ones", "punching", "reflexes", "rushing_out", "throwing"
  ],
  hidden: [
    "consistency", "important_matches", "injury_proneness", "versatility", "dirtiness"
  ]
};

const POS_CODES = ["GK", "SW", "DL", "DC", "DR", "WBL", "WBR", "DM", "ML", "MC", "MR", "AML", "AMC", "AMR", "ST"];

const WS = {
  uiLang: "tr",
  gameLang: "turkish",
  overview: null,
  terms: { attributes: {}, positions: {}, roles: {}, categories: {}, contract: {}, staff_attributes: {} },
  activeModule: "players",
  pendingEdits: {},
  pendingCount: 0,

  // Module 01 state
  playersRows: [],
  selectedPlayerUid: null,
  playerDetail: null,
  playerSubTab: "attrs",
  playerRawScale: false,
  _playerTimer: null,

  // Module 02 state
  staffMode: "staff",
  staffRows: [],
  selectedStaffUid: null,
  staffDetail: null,
  staffSubTab: "b40",
  staffRawScale: false,
  dofData: null,
  _staffTimer: null,

  // Module 03 state
  clubPaneMode: "clubs",
  clubsRows: [],
  stadiumsRows: [],
  selectedClubUid: null,
  clubDetail: null,
  clubSubTab: "finances",
  selectedStadiumUid: null,
  _clubTimer: null,

  // Module 04 state
  tacticsSub: "tactics",
  tacticsRows: [],
  selectedTacticRow: null,
  lineupData: [],
  _tacticsTimer: null,

  // Module 05 state
  binaryLabMode: "tables",
  rawTableRows: [],
  selectedRawRow: null,
  sectionsList: [],
  selectedSectionDetail: null,
  pregameData: null,
  formulasRef: null,
  _rawTableTimer: null,

  // Module 06 state
  optData: null,
  rulesData: null,
  activeRuleFile: null,

  // Module 07 state
  patchesList: [],
  streamedTables: [],
  onlyUnsortableTables: true,
  streamedFilter: "",

  async init() {
    this.setBusy(true, "INITIALIZING WORKSTATION & IN-MEMORY INDEX...");
    try {
      const res = await this.apiGet(`/api/overview?game_lang=${encodeURIComponent(this.gameLang)}`);
      this.applyOverview(res);
      this.applyUiTranslations();
      await this.loadPlayers();
      this.setBusy(false, "WORKSTATION READY");
    } catch (err) {
      this.setBusy(false, "ERROR: " + err.message);
      this.toast("Init error: " + err.message, true);
    }

    window.addEventListener("keydown", (e) => {
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") {
        e.preventDefault();
        const inp = document.getElementById("omni-search-input");
        if (inp) { inp.focus(); inp.select(); }
      } else if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "s") {
        e.preventDefault();
        if (this.pendingCount > 0) this.commitSaveEdits();
      } else if (e.key === "ArrowDown" || e.key === "ArrowUp") {
        const tag = (document.activeElement && document.activeElement.tagName) || "";
        if (tag === "INPUT" || tag === "TEXTAREA" || tag === "SELECT") return;
        e.preventDefault();
        this.stepGridSelection(e.key === "ArrowDown" ? 1 : -1);
      }
    });
  },

  async apiGet(url) {
    const r = await fetch(url, { cache: "no-store" });
    const data = await r.json();
    if (!r.ok || data.error) throw new Error(data.error || `HTTP ${r.status}`);
    return data;
  },

  async apiPost(url, body) {
    const r = await fetch(url, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body || {})
    });
    const data = await r.json();
    if (!r.ok || data.error) throw new Error(data.error || `HTTP ${r.status}`);
    return data;
  },

  setBusy(busy, msg) {
    const led = document.getElementById("status-led");
    const sm = document.getElementById("status-msg");
    if (led) led.className = busy ? "led busy" : "led";
    if (sm && msg) sm.textContent = msg;
  },

  toast(msg, isErr = false) {
    const el = document.getElementById("ws-toast");
    if (!el) return;
    el.style.display = "inline-flex";
    el.style.borderColor = isErr ? "var(--sig-crimson)" : "var(--sig-amber)";
    el.textContent = msg;
    clearTimeout(this._toastTimer);
    this._toastTimer = setTimeout(() => { el.style.display = "none"; }, 4200);
  },

  esc(val) {
    if (val === null || val === undefined) return "";
    return String(val)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  },

  fmtMoney(v) {
    const n = Number(v || 0);
    if (!Number.isFinite(n)) return "0 €";
    const abs = Math.abs(n);
    const sign = n < 0 ? "-" : "";
    if (abs >= 1e9) return sign + (abs / 1e9).toFixed(2) + "B €";
    if (abs >= 1e6) return sign + (abs / 1e6).toFixed(2) + "M €";
    if (abs >= 1e3) return sign + Math.round(abs / 1e3) + "K €";
    return sign + Math.round(abs) + " €";
  },

  fmtNum(v) {
    const n = Number(v || 0);
    return Number.isFinite(n) ? n.toLocaleString("tr-TR") : "0";
  },

  attrTierClass(val, rawScale = false) {
    const v20 = rawScale ? Math.round((Number(val || 1) + 2) / 5) : Number(val || 1);
    if (v20 >= 16) return "val-elite";
    if (v20 >= 11) return "val-good";
    if (v20 >= 6) return "val-avg";
    return "val-low";
  },

  termAttr(key) {
    const t = (this.terms && (this.terms.player_attributes || this.terms.attributes || this.terms.terms)) || {};
    if (t[key]) return t[key];
    if (key === "free_kicks" && t["free_kick_taking"]) return t["free_kick_taking"];
    return key.replace(/_/g, " ").replace(/\b\w/g, c => c.toUpperCase());
  },

  termStaffAttr(key) {
    const st = (this.terms && this.terms.staff_attributes) || {};
    const at = (this.terms && (this.terms.player_attributes || this.terms.attributes || this.terms.terms)) || {};
    return st[key] || at[key] || key.replace(/_/g, " ").replace(/\b\w/g, c => c.toUpperCase());
  },

  termPos(code) {
    const p = (this.terms && this.terms.positions) || {};
    const k = "pos_" + String(code).toLowerCase();
    return p[k] || p[String(code).toLowerCase()] || code;
  },

  applyOverview(res) {
    this.overview = res;
    if (res.active_game_terms) {
      this.terms = res.active_game_terms;
    }
    const sv = res.active_save;
    const btag = document.getElementById("hdr-build-tag");
    const gd = document.getElementById("ctx-game-date");
    const spath = document.getElementById("status-save-path");
    if (sv) {
      if (btag) btag.textContent = `${sv.game || "FM"} ${sv.build || ""} // ${sv.managed_club_name || "CAREER"}`;
      if (gd) gd.value = sv.game_date || "";
      if (spath) spath.textContent = sv.path || "";
      const cp = document.getElementById("cnt-players");
      const cs = document.getElementById("cnt-staff");
      const cc = document.getElementById("cnt-clubs");
      const csec = document.getElementById("cnt-sections");
      if (cp) cp.textContent = this.fmtNum(sv.players_count || 0);
      if (cs) cs.textContent = this.fmtNum(sv.staff_count || 0);
      if (cc) cc.textContent = this.fmtNum(sv.clubs_count || 0);
      if (csec) csec.textContent = `28+${sv.sections_count || 81}`;
    } else {
      if (btag) btag.textContent = "NO SAVE LOADED";
    }

    // Populate Save Select
    const sSel = document.getElementById("ctx-save-select");
    if (sSel && Array.isArray(res.available_saves)) {
      const curPath = sv ? sv.path : "";
      sSel.innerHTML = res.available_saves.map(s => {
        const sel = s.path === curPath ? "selected" : "";
        const tag = s.is_fm27 ? "[FM27]" : "[FM26]";
        return `<option value="${this.esc(s.path)}" ${sel}>${tag} ${this.esc(s.name)} (${s.size_mb} MB)</option>`;
      }).join("");
    }

    // Populate FM Dir Select
    const dSel = document.getElementById("ctx-fmdir-select");
    if (dSel && Array.isArray(res.available_installs)) {
      dSel.innerHTML = res.available_installs.map(ins => {
        const sel = ins.path === res.active_fm_dir ? "selected" : "";
        return `<option value="${this.esc(ins.path)}" ${sel}>${this.esc(ins.label)} — ${this.esc(ins.name)}</option>`;
      }).join("");
    }

    // Populate 21 Game Languages (.ltc)
    const lSel = document.getElementById("ctx-term-lang");
    if (lSel && Array.isArray(res.game_languages)) {
      const activeLang = (res.active_game_terms && (res.active_game_terms.language || res.active_game_terms.code)) || this.gameLang;
      lSel.innerHTML = res.game_languages.map(l => {
        const lcode = l.key || l.code;
        const sel = lcode === activeLang ? "selected" : "";
        return `<option value="${this.esc(lcode)}" ${sel}>${this.esc(l.native || l.name)} (${this.esc(String(lcode).toUpperCase())})</option>`;
      }).join("");
    }

    // Populate Staff Roles Filter
    const srSel = document.getElementById("sf-role");
    if (srSel && Array.isArray(res.staff_roles_catalog)) {
      srSel.innerHTML = `<option value="">ALL ROLES (${res.staff_roles_catalog.length})</option>` +
        res.staff_roles_catalog.map(r => `<option value="${r.code}">[${r.code}] ${this.esc(this.uiLang === "tr" ? r.tr : r.en)}</option>`).join("");
    }

    // Populate 28 Tables + Extra Select
    const tSel = document.getElementById("blab-table-select");
    if (tSel && Array.isArray(res.tables_catalog)) {
      const extras = [
        ["hall_of_fame", "extra // hall_of_fame"],
        ["takeovers", "extra // board_takeovers"],
        ["shortlists", "extra // shortlists"],
        ["offers", "extra // contract_offers"],
        ["agents", "extra // agents"],
        ["news", "extra // news_items"],
        ["tactics_lineup", "extra // tactics_lineup"]
      ];
      tSel.innerHTML = res.tables_catalog.map(t => `<option value="${this.esc(t)}">table // ${this.esc(t)}</option>`).join("") +
        extras.map(([k, lbl]) => `<option value="${k}">${lbl}</option>`).join("");
    }
  },

  applyUiTranslations() {
    const dict = UI_I18N[this.uiLang] || UI_I18N.tr;
    document.querySelectorAll("[data-i18n]").forEach(el => {
      const key = el.getAttribute("data-i18n");
      if (dict[key]) el.textContent = dict[key];
    });
  },

  switchUiLang(lang) {
    this.uiLang = lang === "en" ? "en" : "tr";
    this.applyUiTranslations();
    this.refreshActiveInspector();
  },

  async switchGameTermsLang(langKey) {
    this.gameLang = langKey;
    this.setBusy(true, `LOADING .LTC LOCALIZATION (${langKey.toUpperCase()})...`);
    try {
      const terms = await this.apiGet(`/api/game-terms?lang=${encodeURIComponent(langKey)}`);
      this.terms = terms;
      const st = document.getElementById("status-terms-active");
      if (st) st.textContent = `TERMS: ${String(terms.language_native || langKey).toUpperCase()} (.LTC)`;
      this.refreshActiveInspector();
      this.setBusy(false, `IN-GAME TERMS UPDATED: ${terms.language_native || langKey}`);
    } catch (err) {
      this.setBusy(false, "ERROR LOADING .LTC TERMS");
      this.toast(err.message, true);
    }
  },

  async switchSave(savePath) {
    if (!savePath) return;
    this.setBusy(true, "SWITCHING ACTIVE SAVE FILE & INDEXING...");
    try {
      const ov = await this.apiPost("/api/context", { save_path: savePath });
      this.resetPendingEdits(true);
      this.applyOverview(ov);
      await this.loadPlayers();
      this.setBusy(false, "SAVE LOADED: " + (ov.active_save ? ov.active_save.file : ""));
    } catch (err) {
      this.setBusy(false, "SAVE LOAD FAILED");
      this.toast(err.message, true);
    }
  },

  async switchFmDir(fmDir) {
    if (!fmDir) return;
    this.setBusy(true, "SWITCHING FM INSTALLATION DIRECTORY...");
    try {
      const ov = await this.apiPost("/api/context", { fm_dir: fmDir });
      this.applyOverview(ov);
      this.setBusy(false, "FM DIRECTORY UPDATED");
    } catch (err) {
      this.setBusy(false, "FM DIR SWITCH FAILED");
      this.toast(err.message, true);
    }
  },

  switchModule(modName) {
    this.activeModule = modName;
    document.querySelectorAll(".mod-tab").forEach(b => {
      b.classList.toggle("active", b.getAttribute("data-mod") === modName);
    });
    document.querySelectorAll(".mod-view").forEach(v => {
      v.classList.toggle("active", v.id === `mod-${modName}`);
    });
    if (modName === "players" && this.playersRows.length === 0) this.loadPlayers();
    if (modName === "staff" && this.staffRows.length === 0) this.loadStaff();
    if (modName === "clubs" && this.clubsRows.length === 0) this.loadClubsOrStadiums();
    if (modName === "tactics" && this.tacticsRows.length === 0) this.loadTacticsSub(this.tacticsSub);
    if (modName === "tables" && this.rawTableRows.length === 0) this.setBinaryLabMode(this.binaryLabMode);
    if (modName === "optimizer" && !this.optData) this.loadOptimizerWorkspace();
    if (modName === "patches" && this.patchesList.length === 0) this.loadPatchesWorkspace();
  },

  refreshActiveInspector() {
    if (this.activeModule === "players" && this.playerDetail) this.renderPlayerInspector();
    if (this.activeModule === "staff" && this.staffDetail && this.staffMode === "staff") this.renderStaffInspector();
    if (this.activeModule === "clubs" && this.clubDetail && this.clubPaneMode === "clubs") this.renderClubInspector();
  },

  onOmniInput(val) {
    const q = (val || "").trim();
    if (this.activeModule === "players") {
      const pf = document.getElementById("pf-q");
      if (pf) { pf.value = q; this.debouncePlayers(); }
    } else if (this.activeModule === "staff") {
      const sf = document.getElementById("sf-q");
      if (sf) { sf.value = q; this.debounceStaff(); }
    } else if (this.activeModule === "clubs") {
      const cf = document.getElementById("cf-q");
      if (cf) { cf.value = q; this.debounceClubsOrStadiums(); }
    } else if (this.activeModule === "tables") {
      const bf = document.getElementById("blab-q");
      if (bf) { bf.value = q; this.debounceRawTable(); }
    }
  },

  stepGridSelection(delta) {
    if (this.activeModule === "players" && this.playersRows.length > 0) {
      const idx = this.playersRows.findIndex(r => r.uid === this.selectedPlayerUid);
      const next = Math.max(0, Math.min(this.playersRows.length - 1, (idx === -1 ? 0 : idx) + delta));
      const row = this.playersRows[next];
      if (row) this.selectPlayer(row.uid);
    } else if (this.activeModule === "staff" && this.staffRows.length > 0 && this.staffMode === "staff") {
      const idx = this.staffRows.findIndex(r => r.uid === this.selectedStaffUid);
      const next = Math.max(0, Math.min(this.staffRows.length - 1, (idx === -1 ? 0 : idx) + delta));
      const row = this.staffRows[next];
      if (row) this.selectStaff(row.uid);
    } else if (this.activeModule === "clubs" && this.clubPaneMode === "clubs" && this.clubsRows.length > 0) {
      const idx = this.clubsRows.findIndex(r => r.uid === this.selectedClubUid);
      const next = Math.max(0, Math.min(this.clubsRows.length - 1, (idx === -1 ? 0 : idx) + delta));
      const row = this.clubsRows[next];
      if (row) this.selectClub(row.uid);
    }
  },

  /* STAGING & COMMITTING SAVE EDITS */
  _bumpDirty() {
    this.pendingCount += 1;
    const pill = document.getElementById("dirty-indicator");
    const cnt = document.getElementById("dirty-count");
    if (cnt) cnt.textContent = String(this.pendingCount);
    if (pill) pill.classList.toggle("has-edits", this.pendingCount > 0);
  },

  stageGlobal(key, val) {
    this.pendingEdits[key] = val;
    this._bumpDirty();
  },

  stagePlayerField(uid, field, val) {
    this.pendingEdits.player_uid = Number(uid);
    if (!this.pendingEdits.player_fields) this.pendingEdits.player_fields = {};
    this.pendingEdits.player_fields[field] = val;
    this._bumpDirty();
  },

  stagePlayerAttr(uid, attrKey, val, inputEl) {
    this.pendingEdits.player_uid = Number(uid);
    this.pendingEdits.raw_attribute_scale = Boolean(this.playerRawScale);
    if (!this.pendingEdits.attributes) this.pendingEdits.attributes = {};
    this.pendingEdits.attributes[attrKey] = Number(val);
    if (inputEl) {
      inputEl.className = `attr-input ${this.attrTierClass(val, this.playerRawScale)}`;
    }
    this._bumpDirty();
  },

  stagePlayerPos(uid, posCode, val) {
    this.pendingEdits.player_uid = Number(uid);
    if (!this.pendingEdits.positions) this.pendingEdits.positions = {};
    this.pendingEdits.positions[posCode] = Number(val);
    this._bumpDirty();
  },

  stagePlayerPers(uid, persKey, val) {
    this.pendingEdits.player_uid = Number(uid);
    if (!this.pendingEdits.personality) this.pendingEdits.personality = {};
    this.pendingEdits.personality[persKey] = Number(val);
    this._bumpDirty();
  },

  stagePlayerContract(uid, field, val) {
    this.pendingEdits.player_uid = Number(uid);
    if (!this.pendingEdits.contract_fields) this.pendingEdits.contract_fields = {};
    this.pendingEdits.contract_fields[field] = val;
    this._bumpDirty();
  },

  stagePlayerSeasonStats(uid, field, val) {
    this.pendingEdits.player_uid = Number(uid);
    if (!this.pendingEdits.season_stats_fields) this.pendingEdits.season_stats_fields = { slot: "league" };
    this.pendingEdits.season_stats_fields[field] = val;
    this._bumpDirty();
  },

  stageClubField(uid, field, val) {
    this.pendingEdits.club_uid = Number(uid);
    if (!this.pendingEdits.club_fields) this.pendingEdits.club_fields = {};
    this.pendingEdits.club_fields[field] = val;
    this._bumpDirty();
  },

  stageStadiumField(uid, field, val) {
    this.pendingEdits.stadium_uid = Number(uid);
    if (!this.pendingEdits.stadium_fields) this.pendingEdits.stadium_fields = {};
    this.pendingEdits.stadium_fields[field] = val;
    this._bumpDirty();
  },

  stageStaffField(uid, field, val) {
    this.pendingEdits.staff_uid = Number(uid);
    if (!this.pendingEdits.staff_fields) this.pendingEdits.staff_fields = {};
    this.pendingEdits.staff_fields[field] = val;
    this._bumpDirty();
  },

  stageStaffAttr(uid, attrKey, val) {
    this.pendingEdits.staff_uid = Number(uid);
    this.pendingEdits.raw_block_40_scale = Boolean(this.staffRawScale);
    if (!this.pendingEdits.staff_attributes) this.pendingEdits.staff_attributes = {};
    this.pendingEdits.staff_attributes[attrKey] = Number(val);
    if (this.staffDetail) {
      if (this.staffRawScale) {
        this.staffDetail.block40_raw[attrKey] = Number(val);
        this.staffDetail.block40_20[attrKey] = Math.max(1, Math.min(20, Math.floor((Number(val) + 2) / 5)));
      } else {
        this.staffDetail.block40_20[attrKey] = Number(val);
        this.staffDetail.block40_raw[attrKey] = Number(val) * 5;
      }
      this.recalcLiveCoachStars();
    }
    this._bumpDirty();
  },

  stageStaffPref(uid, prefKey, val) {
    this.pendingEdits.staff_uid = Number(uid);
    if (!this.pendingEdits.staff_preferences) this.pendingEdits.staff_preferences = {};
    this.pendingEdits.staff_preferences[prefKey] = Number(val);
    this._bumpDirty();
  },

  stageStaffPers(uid, persKey, val) {
    this.pendingEdits.staff_uid = Number(uid);
    if (!this.pendingEdits.staff_personality) this.pendingEdits.staff_personality = {};
    this.pendingEdits.staff_personality[persKey] = Number(val);
    this._bumpDirty();
  },

  stageStaffCode(uid, codeKey, val) {
    this.pendingEdits.staff_uid = Number(uid);
    if (!this.pendingEdits.staff_codes) this.pendingEdits.staff_codes = {};
    this.pendingEdits.staff_codes[codeKey] = Number(val);
    this._bumpDirty();
  },

  resetPendingEdits(silent = false) {
    this.pendingEdits = {};
    this.pendingCount = 0;
    const pill = document.getElementById("dirty-indicator");
    const cnt = document.getElementById("dirty-count");
    if (cnt) cnt.textContent = "0";
    if (pill) pill.classList.remove("has-edits");
    if (!silent) {
      this.refreshActiveInspector();
      this.toast("PENDING EDITS CLEARED");
    }
  },

  async commitSaveEdits(customPayload = null) {
    const payload = customPayload || this.pendingEdits;
    if (!payload || Object.keys(payload).length === 0) {
      this.toast("NO PENDING EDITS TO COMMIT");
      return;
    }
    this.setBusy(true, "WRITING IN-PLACE BINARY EDITS TO .FM CONTAINER...");
    try {
      const res = await this.apiPost("/api/save-edit", payload);
      this.resetPendingEdits(true);
      if (res.active_save && this.overview) {
        this.overview.active_save = res.active_save;
        const spath = document.getElementById("status-save-path");
        if (spath) spath.textContent = res.output_path || "";
      }
      this.toast(`COMMITTED (${(res.edits || []).length} OPS) -> ${res.active_save ? res.active_save.file : "OK"}`);
      this.setBusy(false, "SAVE COMMITTED TO: " + (res.output_path || ""));
      if (this.activeModule === "players" && this.selectedPlayerUid) {
        await this.loadPlayers(false);
        await this.selectPlayer(this.selectedPlayerUid);
      } else if (this.activeModule === "staff" && this.selectedStaffUid) {
        await this.loadStaff(false);
        await this.selectStaff(this.selectedStaffUid);
      } else if (this.activeModule === "clubs" && this.selectedClubUid) {
        await this.loadClubsOrStadiums(false);
        await this.selectClub(this.selectedClubUid);
      }
    } catch (err) {
      this.setBusy(false, "COMMIT ERROR: " + err.message);
      this.toast("Commit failed: " + err.message, true);
    }
  },

  /* =========================================================================
     MODULE 01: PLAYERS & ROLES WORKSTATION
     ========================================================================= */
  debouncePlayers() {
    clearTimeout(this._playerTimer);
    this._playerTimer = setTimeout(() => this.loadPlayers(), 120);
  },

  filterManagedClubPlayers() {
    const mName = (this.overview && this.overview.active_save && this.overview.active_save.managed_club_name) || "";
    const mUid = (this.overview && this.overview.active_save && this.overview.active_save.managed_club_uid) || "";
    const inp = document.getElementById("pf-club");
    if (inp) {
      inp.value = mName || String(mUid);
      this.loadPlayers();
    }
  },

  async loadPlayers(autoSelectFirst = true) {
    const q = (document.getElementById("pf-q")?.value || "").trim();
    const pos = document.getElementById("pf-pos")?.value || "";
    const club = (document.getElementById("pf-club")?.value || "").trim();
    const minCa = document.getElementById("pf-minca")?.value || "0";
    const maxAge = document.getElementById("pf-maxage")?.value || "99";
    const sortBy = document.getElementById("pf-sort")?.value || "ca";
    const limit = document.getElementById("pf-limit")?.value || "250";

    const res = await this.apiGet(
      `/api/players?q=${encodeURIComponent(q)}&pos=${encodeURIComponent(pos)}&club=${encodeURIComponent(club)}&min_ca=${minCa}&max_age=${maxAge}&sort_by=${sortBy}&limit=${limit}`
    );
    this.playersRows = res.rows || [];
    const meta = document.getElementById("players-grid-meta");
    if (meta) meta.textContent = `${this.fmtNum(res.total)} MATCHED (SHOWING ${this.playersRows.length})`;

    const tbody = document.getElementById("players-tbody");
    if (tbody) {
      tbody.innerHTML = this.playersRows.map(p => {
        const sel = p.uid === this.selectedPlayerUid ? "selected" : "";
        const injBadge = (p.injuries && p.injuries.length > 0) ? `<span class="badge badge-crimson" style="margin-left:4px;">INJ</span>` : "";
        const susBadge = (p.suspensions_count > 0) ? `<span class="badge badge-amber" style="margin-left:4px;">BAN</span>` : "";
        return `<tr class="${sel}" data-uid="${p.uid}" onclick="WS.selectPlayer(${p.uid})">
          <td><span style="font-weight:600;color:var(--txt-0);">${this.esc(p.name)}</span>${injBadge}${susBadge}<div class="mono" style="font-size:9.5px;color:var(--txt-2);">#${p.uid} · ${this.esc(p.nationality)}</div></td>
          <td class="mono"><span class="badge">${this.esc(p.best_pos)}</span></td>
          <td class="mono">${p.age}</td>
          <td style="color:var(--txt-1);">${this.esc(p.club || "Free Agent")}</td>
          <td class="mono"><span style="color:#34d399;font-weight:700;">${p.ca}</span> <span style="color:var(--txt-2);">/</span> <span style="color:#22d3ee;">${p.pa}</span></td>
          <td class="mono" style="text-align:right;color:var(--txt-1);">${this.fmtMoney(p.value)}</td>
        </tr>`;
      }).join("");
    }

    if (autoSelectFirst && this.playersRows.length > 0) {
      const keep = this.playersRows.find(r => r.uid === this.selectedPlayerUid);
      await this.selectPlayer(keep ? keep.uid : this.playersRows[0].uid);
    }
  },

  async selectPlayer(uid) {
    this.selectedPlayerUid = Number(uid);
    document.querySelectorAll("#players-tbody tr").forEach(tr => {
      tr.classList.toggle("selected", Number(tr.getAttribute("data-uid")) === this.selectedPlayerUid);
    });
    const detail = await this.apiGet(`/api/player-detail?uid=${this.selectedPlayerUid}`);
    this.playerDetail = detail;
    this.renderPlayerInspector();
  },

  setPlayerSubTab(tab) {
    this.playerSubTab = tab;
    this.renderPlayerInspector();
  },

  togglePlayerRawScale() {
    this.playerRawScale = !this.playerRawScale;
    this.renderPlayerInspector();
  },

  async quickPlayerAction(action) {
    if (!this.selectedPlayerUid) return;
    const uid = this.selectedPlayerUid;
    if (action === "max_out") {
      await this.commitSaveEdits({ player_uid: uid, max_out_player: true });
    } else if (action === "heal") {
      await this.commitSaveEdits({ player_uid: uid, heal_injuries: true });
    } else if (action === "clear_bans") {
      await this.commitSaveEdits({ player_uid: uid, clear_suspensions: true });
    } else if (action === "all_15") {
      const attrs = {};
      Object.values(ATTR_GROUPS).flat().forEach(k => { attrs[k] = this.playerRawScale ? 75 : 15; });
      await this.commitSaveEdits({
        player_uid: uid,
        raw_attribute_scale: this.playerRawScale,
        attributes: attrs
      });
    }
  },

  renderPlayerInspector() {
    const box = document.getElementById("player-inspector");
    if (!box || !this.playerDetail) return;
    const d = this.playerDetail;
    const s = d.summary || {};
    const caAna = d.ca_analytics || {};
    const valEst = (caAna.valuation_model && caAna.valuation_model.estimated_value) || 0;
    const wageEst = (caAna.wage_model && caAna.wage_model.estimated_weekly_wage) || 0;

    let bodyHtml = "";
    if (this.playerSubTab === "attrs") {
      bodyHtml = this.renderPlayerAttrsTab(d);
    } else if (this.playerSubTab === "identity") {
      bodyHtml = this.renderPlayerIdentityTab(d);
    } else if (this.playerSubTab === "contract") {
      bodyHtml = this.renderPlayerContractTab(d);
    } else if (this.playerSubTab === "traits") {
      bodyHtml = this.renderPlayerTraitsTab(d);
    } else if (this.playerSubTab === "relations") {
      bodyHtml = this.renderPlayerRelationsAndStatsTab(d);
    } else if (this.playerSubTab === "roles") {
      bodyHtml = this.renderPlayerRolesTab(d);
    }

    box.innerHTML = `
      <div class="insp-header">
        <div class="insp-title-block">
          <div class="insp-title-row">
            <span class="insp-name">${this.esc(s.name)}</span>
            <span class="badge badge-amber mono">${this.esc(s.best_pos)}</span>
            ${s.squad_number ? `<span class="badge badge-cyan mono">#${s.squad_number}</span>` : ""}
            ${s.on_loan ? `<span class="badge badge-amber mono">LOAN -> ${this.esc(s.loan_parent_club_name)}</span>` : ""}
          </div>
          <div class="insp-sub">
            <span>UID: <strong class="mono">${s.uid}</strong> (DB: ${s.unique_id || s.uid})</span>
            <span>·</span>
            <span>${this.esc(s.nationality)} (ID:${s.nation_id})</span>
            <span>·</span>
            <span>${this.esc(s.club || "Free Agent")} (UID:${s.club_uid || 0})</span>
            <span>·</span>
            <span>${s.age}y (${this.esc(s.birth_date)}) · ${s.height_cm}cm</span>
          </div>
        </div>
        <div class="insp-kpis">
          <div class="kpi-cell">
            <span class="kpi-lbl">CA / PA</span>
            <span class="kpi-val"><span style="color:#34d399;">${s.ca}</span> / <span style="color:#22d3ee;">${s.pa}</span></span>
          </div>
          <div class="kpi-cell" title="Position-Weighted Estimated RCA vs Stored Peak RCA Byte (+118)">
            <span class="kpi-lbl">EST. RCA / B118</span>
            <span class="kpi-val" style="color:var(--sig-amber);">${caAna.estimated_rca || s.ca} <span style="font-size:10px;color:var(--txt-2);">(${s.rca_peak_byte_118 || "—"})</span></span>
          </div>
          <div class="kpi-cell" title="Stored Market Value vs Empirical OLS Model">
            <span class="kpi-lbl">VALUE / MODEL</span>
            <span class="kpi-val">${this.fmtMoney(s.value)} <span style="font-size:9.5px;color:var(--txt-2);">(${this.fmtMoney(valEst)})</span></span>
          </div>
          <div class="kpi-cell" title="Weekly Wage vs Empirical Wage Model">
            <span class="kpi-lbl">WAGE / WK</span>
            <span class="kpi-val">${this.fmtMoney(s.wage)} <span style="font-size:9.5px;color:var(--txt-2);">(${this.fmtMoney(wageEst)})</span></span>
          </div>
        </div>
      </div>

      <div class="subtab-bar">
        <div class="subtab-group">
          <button class="subtab-btn ${this.playerSubTab === 'attrs' ? 'active' : ''}" onclick="WS.setPlayerSubTab('attrs')">1. ATTRIBUTES (52+8)</button>
          <button class="subtab-btn ${this.playerSubTab === 'identity' ? 'active' : ''}" onclick="WS.setPlayerSubTab('identity')">2. IDENTITY, BYTES & 15 POS</button>
          <button class="subtab-btn ${this.playerSubTab === 'contract' ? 'active' : ''}" onclick="WS.setPlayerSubTab('contract')">3. CONTRACT, CLAUSES & MED</button>
          <button class="subtab-btn ${this.playerSubTab === 'traits' ? 'active' : ''}" onclick="WS.setPlayerSubTab('traits')">4. 64-BIT TRAITS (PPM)</button>
          <button class="subtab-btn ${this.playerSubTab === 'relations' ? 'active' : ''}" onclick="WS.setPlayerSubTab('relations')">5. RELATIONS & STATS</button>
          <button class="subtab-btn ${this.playerSubTab === 'roles' ? 'active' : ''}" onclick="WS.setPlayerSubTab('roles')">6. 6D ROLE MATRIX (50x39)</button>
        </div>
        <div style="display:flex;align-items:center;gap:4px;">
          <button class="btn btn-xs ${this.playerRawScale ? 'btn-cyan' : ''}" onclick="WS.togglePlayerRawScale()" title="Toggle 1..20 Display Scale vs 1..100 Internal Deci-Scale">
            SCALE: ${this.playerRawScale ? "1..100 RAW" : "1..20 DISPLAY"}
          </button>
          <button class="btn btn-xs" onclick="WS.quickPlayerAction('all_15')" title="Preset: Set all attributes to 15">ALL 15</button>
          <button class="btn btn-xs btn-emerald" onclick="WS.quickPlayerAction('max_out')" title="Preset: Maximize CA/PA=200, Attributes=20, Fitness=100%, Positive Personality">MAX 200/20</button>
          <button class="btn btn-xs btn-cyan" onclick="WS.quickPlayerAction('heal')" title="Heal all active injuries">HEAL INJ</button>
          <button class="btn btn-xs btn-amber" onclick="WS.quickPlayerAction('clear_bans')" title="Clear all unserved suspensions">CLEAR BANS</button>
        </div>
      </div>

      <div class="insp-body">${bodyHtml}</div>
    `;
  },

  renderPlayerAttrsTab(d) {
    const uid = d.summary.uid;
    const srcAttrs = this.playerRawScale ? (d.raw_attributes || {}) : (d.attributes || {});
    const maxBound = this.playerRawScale ? 100 : 20;
    const caAna = d.ca_analytics || {};
    const posWeights = caAna.position_weights_10 || {};
    const zeroSet = new Set(caAna.zero_ca_cost_extended || []);
    const pers = d.personality || {};
    const persFields = (this.overview && this.overview.personality_fields) || [];

    const renderGroup = (grpKey, title) => {
      const keys = ATTR_GROUPS[grpKey] || [];
      const rows = keys.map(k => {
        const val = srcAttrs[k] !== undefined ? srcAttrs[k] : (this.playerRawScale ? 50 : 10);
        const isZero = zeroSet.has(k);
        const w = posWeights[k];
        const wBadge = w !== undefined ? `<span class="tag-w ${w >= 6 ? 'high' : ''}" title="CA Weight for ${caAna.position_group}">w:${w}</span>` : "";
        const zBadge = isZero ? `<span class="tag-0ca" title="Zero CA Cost Attribute (Free to set to 20 without consuming RCA)">0-CA</span>` : "";
        return `<div class="attr-row">
          <span class="attr-name" title="${this.esc(k)}">${this.esc(this.termAttr(k))}</span>
          <span class="attr-badges">${zBadge}${wBadge}</span>
          <input type="number" min="1" max="${maxBound}" value="${val}" class="attr-input ${this.attrTierClass(val, this.playerRawScale)}"
            onchange="WS.stagePlayerAttr(${uid}, '${k}', this.value, this)">
        </div>`;
      }).join("");
      return `<div class="panel-box">
        <div class="panel-head"><span>${title}</span><span class="mono">1..${maxBound}</span></div>
        <div class="panel-content">${rows}</div>
      </div>`;
    };

    const persRows = persFields.map(([pk, trLbl, enLbl]) => {
      const val = pers[pk] !== undefined ? pers[pk] : 10;
      const lbl = this.uiLang === "tr" ? trLbl : enLbl;
      return `<div class="attr-row">
        <span class="attr-name">${this.esc(lbl)}</span>
        <span class="attr-badges"><span class="tag-0ca">PERS</span></span>
        <input type="number" min="1" max="20" value="${val}" class="attr-input ${this.attrTierClass(val, false)}"
          onchange="WS.stagePlayerPers(${uid}, '${pk}', this.value)">
      </div>`;
    }).join("");

    return `
      <div class="tech-grid-4">
        ${renderGroup("technical", "TECHNICAL (14)")}
        ${renderGroup("mental", "MENTAL (14)")}
        <div>
          ${renderGroup("physical", "PHYSICAL (8)")}
          <div style="height:8px;"></div>
          ${renderGroup("hidden", "HIDDEN ENGINE ATTRIBUTES (5)")}
        </div>
        <div>
          ${renderGroup("goalkeeping", "GOALKEEPING (11)")}
          <div style="height:8px;"></div>
          <div class="panel-box">
            <div class="panel-head"><span>PERSONALITY (8)</span><span class="mono">1..20</span></div>
            <div class="panel-content">${persRows}</div>
          </div>
        </div>
      </div>
    `;
  },

  renderPlayerIdentityTab(d) {
    const s = d.summary || {};
    const uid = s.uid;
    const pos = d.positions || {};
    const nations = (this.overview && this.overview.nations_catalog) || [];
    const natOpts = nations.map(n => `<option value="${n.id}" ${n.id === s.nation_id ? 'selected' : ''}>${this.esc(this.uiLang === 'tr' ? n.tr : n.en)} (#${n.id})</option>`).join("");

    const famLabel = (v) => {
      const n = Number(v || 1);
      if (n >= 19) return "1.00x NAT";
      if (n >= 15) return "0.93x ACC";
      if (n >= 11) return "0.84x CMP";
      if (n >= 5) return "0.72x UNC";
      return "0.55x MK";
    };

    const posInputs = POS_CODES.map(code => {
      const v = pos[code] !== undefined ? pos[code] : 1;
      return `<div class="f-cell">
        <div class="f-lbl"><span>${code} — ${this.esc(this.termPos(code))}</span><span class="mono" style="color:var(--sig-cyan);">${famLabel(v)}</span></div>
        <input type="number" min="1" max="20" value="${v}" class="f-ctrl ${this.attrTierClass(v)}" onchange="WS.stagePlayerPos(${uid}, '${code}', this.value)">
      </div>`;
    }).join("");

    return `
      <div class="tech-grid-2">
        <div class="panel-box">
          <div class="panel-head"><span>ABILITY, REPUTATION, CLUB & PHYSICAL IDENTITY</span><span>DIRECT BINARY EDIT</span></div>
          <div class="panel-content">
            <div class="field-grid">
              <div class="f-cell"><div class="f-lbl"><span>CURRENT ABILITY (CA)</span><span>1..200</span></div><input type="number" min="1" max="200" value="${s.ca}" class="f-ctrl" onchange="WS.stagePlayerField(${uid}, 'ca', this.value)"></div>
              <div class="f-cell"><div class="f-lbl"><span>POTENTIAL ABILITY (PA)</span><span>1..200</span></div><input type="number" min="1" max="200" value="${s.pa}" class="f-ctrl" onchange="WS.stagePlayerField(${uid}, 'pa', this.value)"></div>
              <div class="f-cell"><div class="f-lbl"><span>HOME REPUTATION</span><span>0..10000</span></div><input type="number" min="0" max="10000" value="${s.home_rep}" class="f-ctrl" onchange="WS.stagePlayerField(${uid}, 'home_rep', this.value)"></div>
              <div class="f-cell"><div class="f-lbl"><span>CURRENT REPUTATION</span><span>0..10000</span></div><input type="number" min="0" max="10000" value="${s.current_rep}" class="f-ctrl" onchange="WS.stagePlayerField(${uid}, 'current_rep', this.value)"></div>
              <div class="f-cell"><div class="f-lbl"><span>WORLD REPUTATION</span><span>0..10000</span></div><input type="number" min="0" max="10000" value="${s.world_rep}" class="f-ctrl" onchange="WS.stagePlayerField(${uid}, 'world_rep', this.value)"></div>
              <div class="f-cell"><div class="f-lbl"><span>REP BUCKET</span><span>0..255</span></div><input type="number" min="0" max="255" value="${s.reputation_bucket || 0}" class="f-ctrl" onchange="WS.stagePlayerField(${uid}, 'reputation_bucket', this.value)"></div>
              <div class="f-cell"><div class="f-lbl"><span>TRANSFER VALUE (€)</span><span>INT32</span></div><input type="number" min="0" value="${s.value}" class="f-ctrl" onchange="WS.stagePlayerField(${uid}, 'value', this.value)"></div>
              <div class="f-cell"><div class="f-lbl"><span>CONDITION (%)</span><span>0..100</span></div><input type="number" min="0" max="100" value="${s.condition}" class="f-ctrl" onchange="WS.stagePlayerField(${uid}, 'condition', this.value)"></div>
              <div class="f-cell"><div class="f-lbl"><span>MATCH SHARPNESS (%)</span><span>0..100</span></div><input type="number" min="0" max="100" value="${s.sharpness}" class="f-ctrl" onchange="WS.stagePlayerField(${uid}, 'sharpness', this.value)"></div>
              <div class="f-cell"><div class="f-lbl"><span>BIRTH DATE</span><span>YYYY-MM-DD</span></div><input type="text" value="${this.esc(s.birth_date)}" class="f-ctrl" onchange="WS.stagePlayerField(${uid}, 'birth_date', this.value)"></div>
              <div class="f-cell"><div class="f-lbl"><span>AGE (YEARS)</span><span>14..60</span></div><input type="number" min="14" max="60" value="${s.age}" class="f-ctrl" onchange="WS.stagePlayerField(${uid}, 'age', this.value)"></div>
              <div class="f-cell"><div class="f-lbl"><span>PRIMARY NATION</span><span>ID:${s.nation_id}</span></div><select class="f-ctrl" onchange="WS.stagePlayerField(${uid}, 'nation_id', this.value)">${natOpts}</select></div>
              <div class="f-cell"><div class="f-lbl"><span>CLUB UID</span><span>TRANSFER</span></div><input type="number" value="${s.club_uid || 0}" class="f-ctrl" onchange="WS.stagePlayerField(${uid}, 'club_uid', this.value)"></div>
              <div class="f-cell"><div class="f-lbl"><span>TEAM ID</span><span>SQUAD</span></div><input type="number" value="${s.team_id || 0}" class="f-ctrl" onchange="WS.stagePlayerField(${uid}, 'team_id', this.value)"></div>
              <div class="f-cell"><div class="f-lbl"><span>CLUB JOIN DATE</span><span>YYYY-MM-DD</span></div><input type="text" value="${this.esc(s.club_join_date)}" class="f-ctrl" onchange="WS.stagePlayerField(${uid}, 'club_join_date', this.value)"></div>
              <div class="f-cell"><div class="f-lbl"><span>HEIGHT (CM)</span><span>140..220</span></div><input type="number" min="140" max="220" value="${s.height_cm}" class="f-ctrl" onchange="WS.stagePlayerField(${uid}, 'height_cm', this.value)"></div>
              <div class="f-cell"><div class="f-lbl"><span>LEFT FOOT (1..20)</span><span>RAW:${s.raw_left_foot}</span></div><input type="number" min="1" max="20" value="${s.left_foot}" class="f-ctrl" onchange="WS.stagePlayerField(${uid}, 'left_foot', this.value)"></div>
              <div class="f-cell"><div class="f-lbl"><span>RIGHT FOOT (1..20)</span><span>RAW:${s.raw_right_foot}</span></div><input type="number" min="1" max="20" value="${s.right_foot}" class="f-ctrl" onchange="WS.stagePlayerField(${uid}, 'right_foot', this.value)"></div>
            </div>

            <div style="margin-top:10px;border-top:1px solid var(--line-0);padding-top:8px;">
              <div class="ctx-label" style="margin-bottom:6px;color:var(--sig-cyan);">DISCOVERED HIDDEN TAIL BYTES (GAME_DB +117..+123) & NAME POOL POINTERS</div>
              <div class="field-grid">
                <div class="f-cell"><div class="f-lbl"><span>SQUAD NUMBER (+117)</span><span>1..99</span></div><input type="number" min="0" max="99" value="${s.squad_number || 0}" class="f-ctrl" onchange="WS.stagePlayerField(${uid}, 'squad_number', this.value)"></div>
                <div class="f-cell"><div class="f-lbl"><span>BODY TYPE CODE (+123)</span><span>1..10</span></div><input type="number" min="0" max="255" value="${s.body_type_code !== null && s.body_type_code !== undefined ? s.body_type_code : 2}" class="f-ctrl" onchange="WS.stagePlayerField(${uid}, 'body_type_code', this.value)"></div>
                <div class="f-cell"><div class="f-lbl"><span>PEAK RCA BYTE (+118)</span><span>TELEMETRY</span></div><input type="text" readonly value="${s.rca_peak_byte_118 !== null && s.rca_peak_byte_118 !== undefined ? s.rca_peak_byte_118 : 'N/A'}" class="f-ctrl" style="color:var(--sig-amber);"></div>
                <div class="f-cell"><div class="f-lbl"><span>PA MIRROR BYTE (+119)</span><span>SYNCED W/ PA</span></div><input type="text" readonly value="${s.pa_copy_byte_119 !== null && s.pa_copy_byte_119 !== undefined ? s.pa_copy_byte_119 : 'N/A'}" class="f-ctrl" style="color:var(--sig-cyan);"></div>
                <div class="f-cell"><div class="f-lbl"><span>FIRST NAME POOL ID</span><span>OPTIONAL</span></div><input type="number" placeholder="Keep current" class="f-ctrl" onchange="WS.stagePlayerField(${uid}, 'first_name_id', this.value)"></div>
                <div class="f-cell"><div class="f-lbl"><span>SURNAME POOL ID</span><span>OPTIONAL</span></div><input type="number" placeholder="Keep current" class="f-ctrl" onchange="WS.stagePlayerField(${uid}, 'surname_id', this.value)"></div>
                <div class="f-cell"><div class="f-lbl"><span>COMMON NAME POOL ID</span><span>OPTIONAL</span></div><input type="number" placeholder="Keep current" class="f-ctrl" onchange="WS.stagePlayerField(${uid}, 'common_name_id', this.value)"></div>
                <div class="f-cell"><div class="f-lbl"><span>HOME-GROWN CLUBS</span><span>RESOLVED</span></div><input type="text" readonly value="${this.esc((s.home_grown_club_names || []).join(', ') || 'None')}" class="f-ctrl"></div>
              </div>
            </div>
          </div>
        </div>

        <div class="panel-box">
          <div class="panel-head"><span>15 POSITIONAL FAMILIARITY RATINGS (1..20)</span><span>DECISION MULTIPLIER: 19-20=1.00x | 15-18=0.93x | 11-14=0.84x</span></div>
          <div class="panel-content">
            <div class="field-grid">${posInputs}</div>
          </div>
        </div>
      </div>
    `;
  },

  renderPlayerContractTab(d) {
    const s = d.summary || {};
    const uid = s.uid;
    const ct = d.contract || {};
    const sqCat = (this.overview && this.overview.squad_statuses_catalog) || [];
    const clCat = (this.overview && this.overview.clause_kinds_catalog) || [];

    const sqOpts = `<option value="">— Select —</option>` + sqCat.map(st => {
      const sel = st.code === ct.squad_status ? "selected" : "";
      return `<option value="${st.code}" ${sel}>[${st.code}] ${this.esc(this.uiLang === 'tr' ? st.tr : st.en)}</option>`;
    }).join("");

    const clauseRows = (ct.clauses || []).map(cl => {
      return `<tr>
        <td class="mono">#${cl.index}</td>
        <td class="mono">0x${Number(cl.kind || 0).toString(16).toUpperCase()} (${this.esc(cl.kind_name)})</td>
        <td class="mono"><input type="number" value="${cl.value || 0}" class="f-input mono" style="width:130px;" onchange="WS.stageClauseUpdate(${uid}, ${cl.kind}, this.value, ${cl.parameter || 0})"></td>
        <td class="mono">${cl.parameter !== null && cl.parameter !== undefined ? cl.parameter : "—"}</td>
      </tr>`;
    }).join("") || `<tr><td colspan="4" style="color:var(--txt-2);padding:8px;">No active contract clauses on record. Use the adder below to patch/update a clause.</td></tr>`;

    const clKindOpts = clCat.map(c => `<option value="${c.code}">[0x${c.code.toString(16).toUpperCase()}] ${this.esc(this.uiLang === 'tr' ? c.tr : c.en)}</option>`).join("");

    const injRows = (s.all_injuries || []).map((inj, idx) => `
      <tr>
        <td class="mono">#${idx} (${this.esc(inj.kind)})</td>
        <td>${this.esc(inj.name)} (ID: ${inj.type_id})</td>
        <td class="mono">${this.esc(inj.date)}</td>
      </tr>
    `).join("") || `<tr><td colspan="3" style="color:var(--sig-emerald);padding:6px;">Player is 100% injury-free.</td></tr>`;

    const suspRows = (s.suspensions || []).map((sp, idx) => `
      <tr>
        <td class="mono">#${idx}</td>
        <td>${this.esc(sp.scope)} (Code: ${sp.scope_code})</td>
        <td class="mono">${this.esc(sp.competition_name || sp.competition_id || sp.nation_id || "—")}</td>
        <td class="mono">${this.esc(sp.issued_date)}</td>
      </tr>
    `).join("") || `<tr><td colspan="4" style="color:var(--sig-emerald);padding:6px;">No active suspensions.</td></tr>`;

    return `
      <div class="tech-grid-2">
        <div class="panel-box">
          <div class="panel-head"><span>ACTIVE CONTRACT & FINANCIAL PACKAGE (MONEY_A / MONEY_B / MONEY_C)</span><span>${ct.has_contract ? "CONTRACT ACTIVE" : "NO CONTRACT"}</span></div>
          <div class="panel-content">
            <div class="field-grid">
              <div class="f-cell"><div class="f-lbl"><span>WEEKLY WAGE (€)</span><span>INT32</span></div><input type="number" min="0" value="${ct.wage || 0}" class="f-ctrl" onchange="WS.stagePlayerContract(${uid}, 'wage', this.value)"></div>
              <div class="f-cell"><div class="f-lbl"><span>START DATE</span><span>YYYY-MM-DD</span></div><input type="text" value="${this.esc(ct.start_date)}" class="f-ctrl" onchange="WS.stagePlayerContract(${uid}, 'start_date', this.value)"></div>
              <div class="f-cell"><div class="f-lbl"><span>EXPIRY DATE</span><span>YYYY-MM-DD</span></div><input type="text" value="${this.esc(ct.end_date)}" class="f-ctrl" onchange="WS.stagePlayerContract(${uid}, 'end_date', this.value)"></div>
              <div class="f-cell"><div class="f-lbl"><span>SQUAD STATUS</span><span>CODE:${ct.squad_status || 0}</span></div><select class="f-ctrl" onchange="WS.stagePlayerContract(${uid}, 'squad_status', this.value)">${sqOpts}</select></div>
              <div class="f-cell"><div class="f-lbl"><span>CONTRACT TYPE CODE</span><span>0=PT, 1=FT, 2=YTH</span></div><input type="number" min="0" max="15" value="${ct.contract_type !== undefined ? ct.contract_type : 1}" class="f-ctrl" onchange="WS.stagePlayerContract(${uid}, 'contract_type', this.value)"></div>
              <div class="f-cell"><div class="f-lbl"><span>SIGNING / LOYALTY FEE</span><span>MONEY_A (€)</span></div><input type="number" min="0" value="${ct.signing_or_loyalty_fee || 0}" class="f-ctrl" onchange="WS.stagePlayerContract(${uid}, 'signing_or_loyalty_fee', this.value)"></div>
              <div class="f-cell"><div class="f-lbl"><span>AGENT FEE</span><span>MONEY_B (€)</span></div><input type="number" min="0" value="${ct.agent_fee || 0}" class="f-ctrl" onchange="WS.stagePlayerContract(${uid}, 'agent_fee', this.value)"></div>
              <div class="f-cell"><div class="f-lbl"><span>PACKAGE BONUS</span><span>MONEY_C (€)</span></div><input type="number" min="0" value="${ct.package_bonus || 0}" class="f-ctrl" onchange="WS.stagePlayerContract(${uid}, 'package_bonus', this.value)"></div>
              <div class="f-cell"><div class="f-lbl"><span>OPTION / REF YEAR (E12)</span><span>YEAR</span></div><input type="number" value="${ct.option_or_reference_year || ''}" placeholder="None" class="f-ctrl" onchange="WS.stagePlayerContract(${uid}, 'option_or_reference_year', this.value)"></div>
            </div>

            <div style="margin-top:10px;border-top:1px solid var(--line-0);padding-top:8px;">
              <div class="ctx-label" style="margin-bottom:6px;color:var(--sig-amber);">CONTRACT CLAUSES (${(ct.clauses || []).length})</div>
              <table class="data-grid">
                <thead><tr><th style="width:45px;">IDX</th><th>CLAUSE KIND</th><th style="width:140px;">VALUE (€ / %)</th><th style="width:70px;">PARAM</th></tr></thead>
                <tbody>${clauseRows}</tbody>
              </table>
              <div style="display:flex;gap:6px;margin-top:8px;align-items:center;">
                <select id="new-clause-kind" class="f-select mono" style="flex:1;">${clKindOpts}</select>
                <input id="new-clause-val" type="number" class="f-input mono" style="width:120px;" placeholder="Amount (€)" value="50000000">
                <input id="new-clause-param" type="number" class="f-input mono" style="width:65px;" placeholder="Param">
                <button class="btn btn-xs btn-amber" onclick="WS.addStageClause(${uid})">STAGE CLAUSE</button>
              </div>
            </div>
          </div>
        </div>

        <div class="panel-box">
          <div class="panel-head"><span>MEDICAL (INJURIES) & DISCIPLINARY (SUSPENSIONS)</span><span>INJURY_MANAGER.DAT</span></div>
          <div class="panel-content">
            <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:5px;">
              <span class="ctx-label">ACTIVE & RECENT INJURIES (${(s.all_injuries || []).length})</span>
              <button class="btn btn-xs btn-cyan" onclick="WS.quickPlayerAction('heal')">INSTANT HEAL ALL</button>
            </div>
            <table class="data-grid" style="margin-bottom:12px;">
              <thead><tr><th style="width:90px;">SLOT</th><th>INJURY TYPE</th><th style="width:95px;">RETURN / DATE</th></tr></thead>
              <tbody>${injRows}</tbody>
            </table>

            <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:5px;">
              <span class="ctx-label">UNSERVED SUSPENSIONS (${(s.suspensions || []).length})</span>
              <button class="btn btn-xs btn-amber" onclick="WS.quickPlayerAction('clear_bans')">CLEAR ALL BANS</button>
            </div>
            <table class="data-grid">
              <thead><tr><th style="width:55px;">IDX</th><th>SCOPE</th><th>COMPETITION / NATION</th><th style="width:95px;">ISSUED</th></tr></thead>
              <tbody>${suspRows}</tbody>
            </table>
          </div>
        </div>
      </div>
    `;
  },

  stageClauseUpdate(uid, kindCode, val, param) {
    this.pendingEdits.player_uid = Number(uid);
    if (!this.pendingEdits.clause_updates) this.pendingEdits.clause_updates = [];
    this.pendingEdits.clause_updates.push({
      kind: Number(kindCode),
      value: Number(val),
      parameter: param ? Number(param) : null
    });
    this._bumpDirty();
  },

  addStageClause(uid) {
    const k = document.getElementById("new-clause-kind")?.value;
    const v = document.getElementById("new-clause-val")?.value;
    const p = document.getElementById("new-clause-param")?.value;
    if (k === undefined || v === "") return;
    this.stageClauseUpdate(uid, k, v, p);
    this.toast(`Clause 0x${Number(k).toString(16).toUpperCase()} staged (${this.fmtMoney(v)})`);
  },

  renderPlayerTraitsTab(d) {
    const uid = d.summary.uid;
    const activeSet = new Set(d.active_trait_bits || []);
    const catalog = (this.overview && this.overview.player_traits_catalog) || [];
    const namedMap = {};
    catalog.forEach(t => { namedMap[t.bit] = t; });

    const namedCards = catalog.map(t => {
      const isOn = activeSet.has(t.bit);
      const lbl = this.uiLang === "tr" ? t.tr : t.en;
      return `<div class="f-cell" style="cursor:pointer;border-color:${isOn ? 'var(--sig-amber)' : 'var(--line-0)'};background:${isOn ? 'var(--sig-amber-dim)' : 'var(--bg-0)'};"
        onclick="WS.toggleTraitBit(${uid}, ${t.bit})">
        <div class="f-lbl"><span class="mono">BIT ${t.bit}</span><span class="mono">${isOn ? "ACTIVE [1]" : "OFF [0]"}</span></div>
        <div style="font-weight:600;color:${isOn ? '#fbbf24' : 'var(--txt-0)'};">${this.esc(lbl)}</div>
        <div class="mono" style="font-size:9.5px;color:var(--txt-2);">${this.esc(t.key)}</div>
      </div>`;
    }).join("");

    let bitMatrix = "";
    for (let b = 0; b < 64; b++) {
      const isOn = activeSet.has(b);
      const nm = namedMap[b] ? (this.uiLang === "tr" ? namedMap[b].tr : namedMap[b].en) : `Raw Trait Bit #${b}`;
      bitMatrix += `<div class="bit-cell ${isOn ? 'on' : ''}" title="Bit ${b}: ${this.esc(nm)}" onclick="WS.toggleTraitBit(${uid}, ${b})">
        <span>B${b}</span>
        <span>${isOn ? "1" : "0"}</span>
      </div>`;
    }

    return `
      <div class="panel-box" style="margin-bottom:8px;">
        <div class="panel-head"><span>NAMED PLAYER TRAITS (VERIFIED IN-GAME PPM BITMASK)</span><span class="mono">RAW INT64: ${this.esc(d.trait_bits_str || "0")}</span></div>
        <div class="panel-content">
          <div class="field-grid">${namedCards}</div>
        </div>
      </div>
      <div class="panel-box">
        <div class="panel-head"><span>UNIVERSAL 64-BIT TRAIT BITMASK MATRIX (BITS 0..63 — CLICK ANY BIT TO TOGGLE)</span><span class="mono">ACTIVE BITS: ${(d.active_trait_bits || []).join(", ") || "NONE"}</span></div>
        <div class="panel-content">
          <div class="bit-grid-64">${bitMatrix}</div>
        </div>
      </div>
    `;
  },

  toggleTraitBit(uid, bit) {
    if (!this.playerDetail) return;
    const set = new Set(this.playerDetail.active_trait_bits || []);
    if (set.has(bit)) set.delete(bit);
    else set.add(bit);
    const arr = Array.from(set).sort((a, b) => a - b);
    this.playerDetail.active_trait_bits = arr;
    let mask = 0n;
    arr.forEach(b => { mask |= (1n << BigInt(b)); });
    this.playerDetail.trait_bits_str = mask.toString();
    this.pendingEdits.player_uid = Number(uid);
    this.pendingEdits.trait_bits = mask.toString();
    this._bumpDirty();
    this.renderPlayerInspector();
  },

  renderPlayerRelationsAndStatsTab(d) {
    const s = d.summary || {};
    const uid = s.uid;
    const rels = s.relations || [];
    const relRows = rels.map(r => `
      <tr>
        <td class="mono">#${r.entry_index}</td>
        <td>${this.esc(r.type_tr)} <span class="mono" style="color:var(--txt-2);">(${r.kind},${r.role})</span></td>
        <td><strong>${this.esc(r.target_name)}</strong></td>
        <td class="mono"><input type="number" value="${r.referenced_id}" class="f-input mono" style="width:95px;" onchange="WS.stagePlayerRelation(${uid}, ${r.entry_index}, this.value, ${r.kind}, ${r.role}, ${r.qualifier})"></td>
        <td class="mono"><input type="number" value="${r.qualifier}" class="f-input mono" style="width:60px;" onchange="WS.stagePlayerRelation(${uid}, ${r.entry_index}, ${r.referenced_id}, ${r.kind}, ${r.role}, this.value)"></td>
      </tr>
    `).join("") || `<tr><td colspan="5" style="color:var(--txt-2);padding:8px;">No decoded PersonBlock relation entries for this player.</td></tr>`;

    return `
      <div class="tech-grid-2">
        <div class="panel-box">
          <div class="panel-head"><span>PERSONBLOCK RELATION ENTRIES (CLUBS, PEOPLE, LANGUAGES, HOME-GROWN)</span><span>${rels.length} ENTRIES</span></div>
          <div class="panel-content">
            <div style="margin-bottom:8px;font-size:11px;color:var(--txt-1);">
              <strong>Favoured Clubs:</strong> ${this.esc((s.favoured_clubs || []).join(", ") || "—")} ·
              <strong>Favoured People:</strong> ${this.esc((s.favoured_people || []).join(", ") || "—")}
            </div>
            <table class="data-grid">
              <thead><tr><th style="width:42px;">IDX</th><th>RELATION TYPE</th><th>TARGET</th><th style="width:105px;">REF ID</th><th style="width:70px;">QUAL</th></tr></thead>
              <tbody>${relRows}</tbody>
            </table>
          </div>
        </div>

        <div class="panel-box">
          <div class="panel-head"><span>CURRENT SEASON STATS & CAREER HISTORY IN-PLACE EDITOR</span><span>SPAN_REGION + ARCHIVE</span></div>
          <div class="panel-content">
            <div class="ctx-label" style="margin-bottom:5px;color:var(--sig-amber);">EDIT CURRENT SEASON STATISTICS (AUTOMATICALLY SYNCS OVERALL = LEAGUE + CUP + CONTINENTAL)</div>
            <div class="field-grid">
              <div class="f-cell"><div class="f-lbl"><span>COMPETITION SLOT</span></div>
                <select class="f-ctrl" onchange="WS.stagePlayerSeasonStats(${uid}, 'slot', this.value)">
                  <option value="league">League</option>
                  <option value="cup">Cup</option>
                  <option value="continental">Continental</option>
                  <option value="overall">Overall</option>
                </select>
              </div>
              <div class="f-cell"><div class="f-lbl"><span>STARTS</span></div><input type="number" min="0" placeholder="Keep" class="f-ctrl" onchange="WS.stagePlayerSeasonStats(${uid}, 'starts', this.value)"></div>
              <div class="f-cell"><div class="f-lbl"><span>SUB APPS</span></div><input type="number" min="0" placeholder="Keep" class="f-ctrl" onchange="WS.stagePlayerSeasonStats(${uid}, 'substitute_appearances', this.value)"></div>
              <div class="f-cell"><div class="f-lbl"><span>GOALS</span></div><input type="number" min="0" placeholder="Keep" class="f-ctrl" onchange="WS.stagePlayerSeasonStats(${uid}, 'goals', this.value)"></div>
              <div class="f-cell"><div class="f-lbl"><span>ASSISTS</span></div><input type="number" min="0" placeholder="Keep" class="f-ctrl" onchange="WS.stagePlayerSeasonStats(${uid}, 'assists', this.value)"></div>
              <div class="f-cell"><div class="f-lbl"><span>MINUTES</span></div><input type="number" min="0" placeholder="Keep" class="f-ctrl" onchange="WS.stagePlayerSeasonStats(${uid}, 'minutes', this.value)"></div>
              <div class="f-cell"><div class="f-lbl"><span>POTM AWARDS</span></div><input type="number" min="0" placeholder="Keep" class="f-ctrl" onchange="WS.stagePlayerSeasonStats(${uid}, 'player_of_the_match', this.value)"></div>
              <div class="f-cell"><div class="f-lbl"><span>YELLOW CARDS</span></div><input type="number" min="0" placeholder="Keep" class="f-ctrl" onchange="WS.stagePlayerSeasonStats(${uid}, 'yellow_cards', this.value)"></div>
              <div class="f-cell"><div class="f-lbl"><span>RED CARDS</span></div><input type="number" min="0" placeholder="Keep" class="f-ctrl" onchange="WS.stagePlayerSeasonStats(${uid}, 'red_cards', this.value)"></div>
            </div>

            <div style="margin-top:10px;border-top:1px solid var(--line-0);padding-top:8px;">
              <div class="ctx-label" style="margin-bottom:5px;color:var(--sig-cyan);">EDIT CAREER SEASON HISTORY ROW (PLAYER_SEASON_HISTORY)</div>
              <div class="field-grid">
                <div class="f-cell"><div class="f-lbl"><span>ROW INDEX (-1=LATEST)</span></div><input id="sh-idx" type="number" value="-1" class="f-ctrl"></div>
                <div class="f-cell"><div class="f-lbl"><span>SEASON YEAR</span></div><input id="sh-year" type="number" placeholder="e.g. 2027" class="f-ctrl"></div>
                <div class="f-cell"><div class="f-lbl"><span>APPEARANCES</span></div><input id="sh-apps" type="number" placeholder="e.g. 34" class="f-ctrl"></div>
                <div class="f-cell"><div class="f-lbl"><span>GOALS</span></div><input id="sh-goals" type="number" placeholder="e.g. 22" class="f-ctrl"></div>
              </div>
              <button class="btn btn-xs btn-cyan" style="margin-top:6px;" onclick="WS.stageCareerHistoryRow(${uid})">STAGE CAREER HISTORY EDIT</button>
            </div>
          </div>
        </div>
      </div>
    `;
  },

  stagePlayerRelation(uid, entryIndex, refId, kind, role, qualifier) {
    this.pendingEdits.player_uid = Number(uid);
    if (!this.pendingEdits.relation_updates) this.pendingEdits.relation_updates = [];
    this.pendingEdits.relation_updates.push({
      entry_index: Number(entryIndex),
      referenced_id: Number(refId),
      kind: Number(kind),
      role: Number(role),
      qualifier: Number(qualifier)
    });
    this._bumpDirty();
  },

  stageCareerHistoryRow(uid) {
    const idx = document.getElementById("sh-idx")?.value;
    const yr = document.getElementById("sh-year")?.value;
    const apps = document.getElementById("sh-apps")?.value;
    const gls = document.getElementById("sh-goals")?.value;
    this.pendingEdits.player_uid = Number(uid);
    if (!this.pendingEdits.season_history_updates) this.pendingEdits.season_history_updates = [];
    this.pendingEdits.season_history_updates.push({
      row_index: Number(idx || -1),
      season_start_year: yr ? Number(yr) : null,
      appearances: apps ? Number(apps) : null,
      goals: gls ? Number(gls) : null
    });
    this._bumpDirty();
    this.toast("Career history row staged");
  },

  renderPlayerRolesTab(d) {
    const rb = d.role_breakdown || {};
    const topIp = rb.overall_top_in_possession || [];
    const topOop = rb.overall_top_out_of_possession || [];
    const topComb = rb.best_dual_role_combinations || [];
    const byLine = rb.by_position_line || {};

    const ipRows = topIp.map((r, i) => `
      <tr>
        <td class="mono">#${i + 1}</td>
        <td><strong>${this.esc(r.role_name_tr)}</strong> <span class="badge">${this.esc(r.duty)}</span></td>
        <td class="mono">${this.esc(r.position_slot)} (${r.position_rating_1_20}/20)</td>
        <td class="mono" style="color:#34d399;font-weight:700;">${r.effective_role_score_100}% (${r.effective_role_score_20}/20)</td>
        <td class="mono" style="color:var(--sig-amber);">${r.star_rating_5} STAR</td>
      </tr>
    `).join("");

    const oopRows = topOop.map((r, i) => `
      <tr>
        <td class="mono">#${i + 1}</td>
        <td><strong>${this.esc(r.oop_role_name_tr)}</strong></td>
        <td class="mono">${this.esc(r.oop_style)}</td>
        <td class="mono" style="color:#22d3ee;font-weight:700;">${r.effective_oop_score_100}% (${r.effective_oop_score_20}/20)</td>
        <td class="mono" style="color:var(--sig-amber);">${r.star_rating_5} STAR</td>
      </tr>
    `).join("");

    const combRows = topComb.map((c, i) => `
      <tr>
        <td class="mono">#${i + 1} (${this.esc(c.position_line)})</td>
        <td>${this.esc(c.in_possession_tr)} [${this.esc(c.in_possession_duty)}]</td>
        <td>${this.esc(c.out_of_possession_tr)}</td>
        <td class="mono" style="color:#fbbf24;font-weight:700;">${c.combined_dual_score_100}% (${c.combined_star_rating_5} STAR)</td>
      </tr>
    `).join("");

    const lineCards = Object.values(byLine).map(l => `
      <div class="f-cell">
        <div class="f-lbl"><span>LINE: ${this.esc(l.position_line)} (FAM ${l.position_familiarity_1_20}/20)</span><span class="mono" style="color:#34d399;">DUAL: ${l.best_dual_role_score_100 || 0}%</span></div>
        <div style="font-size:10.5px;color:var(--txt-0);"><strong>IP:</strong> ${this.esc(l.best_in_possession || "—")}</div>
        <div style="font-size:10.5px;color:var(--txt-1);"><strong>OOP:</strong> ${this.esc(l.best_out_of_possession || "—")}</div>
      </div>
    `).join("");

    return `
      <div class="tech-grid-2" style="margin-bottom:8px;">
        <div class="panel-box">
          <div class="panel-head"><span>TOP IN-POSSESSION ROLES (50 IP ROLES × DUTIES)</span><span>KEY×2.0 + PREF×1.0</span></div>
          <div class="panel-content">
            <table class="data-grid">
              <thead><tr><th style="width:36px;">#</th><th>ROLE & DUTY</th><th style="width:90px;">SLOT</th><th style="width:110px;">SCORE</th><th style="width:55px;">STARS</th></tr></thead>
              <tbody>${ipRows}</tbody>
            </table>
          </div>
        </div>
        <div class="panel-box">
          <div class="panel-head"><span>TOP OUT-OF-POSSESSION ROLES (39 OP* ROLES)</span><span>SIMATCH.FMF WEIGHTS</span></div>
          <div class="panel-content">
            <table class="data-grid">
              <thead><tr><th style="width:36px;">#</th><th>OOP ROLE</th><th style="width:120px;">STYLE</th><th style="width:110px;">SCORE</th><th style="width:55px;">STARS</th></tr></thead>
              <tbody>${oopRows}</tbody>
            </table>
          </div>
        </div>
      </div>

      <div class="tech-grid-2">
        <div class="panel-box">
          <div class="panel-head"><span>BEST DUAL-ROLE COMBINATIONS (0.55 × IP + 0.45 × OOP)</span><span>FM26/27 DUAL TACTICAL ENGINE</span></div>
          <div class="panel-content">
            <table class="data-grid">
              <thead><tr><th style="width:80px;">LINE</th><th>IN-POSSESSION</th><th>OUT-OF-POSSESSION</th><th style="width:115px;">COMBINED</th></tr></thead>
              <tbody>${combRows}</tbody>
            </table>
          </div>
        </div>
        <div class="panel-box">
          <div class="panel-head"><span>SUITABILITY ACROSS ALL 10 TACTICAL POSITION LINES</span><span>GK..STC</span></div>
          <div class="panel-content">
            <div class="field-grid">${lineCards}</div>
          </div>
        </div>
      </div>
    `;
  },
  /* =========================================================================
     MODULE 02: STAFF, COACH STARS & DIRECTOR OF FOOTBALL (DoF)
     ========================================================================= */
  setStaffMode(mode) {
    this.staffMode = mode;
    document.getElementById("btn-mode-staff")?.classList.toggle("btn-amber", mode === "staff");
    document.getElementById("btn-mode-dof")?.classList.toggle("btn-amber", mode === "dof");
    if (mode === "dof") {
      this.loadDofEngine();
    } else {
      if (this.staffDetail) this.renderStaffInspector();
      else this.loadStaff();
    }
  },

  debounceStaff() {
    clearTimeout(this._staffTimer);
    this._staffTimer = setTimeout(() => this.loadStaff(), 120);
  },

  async loadStaff(autoSelectFirst = true) {
    const q = (document.getElementById("sf-q")?.value || "").trim();
    const role = document.getElementById("sf-role")?.value || "";
    const limit = document.getElementById("sf-limit")?.value || "350";
    const res = await this.apiGet(`/api/staff?q=${encodeURIComponent(q)}&role=${encodeURIComponent(role)}&limit=${limit}`);
    this.staffRows = res.rows || [];
    const meta = document.getElementById("staff-grid-meta");
    if (meta) meta.textContent = `${this.fmtNum(res.total)} STAFF (SHOWING ${this.staffRows.length})`;

    const tbody = document.getElementById("staff-tbody");
    if (tbody) {
      tbody.innerHTML = this.staffRows.map(s => {
        const sel = s.uid === this.selectedStaffUid ? "selected" : "";
        return `<tr class="${sel}" data-uid="${s.uid}" onclick="WS.selectStaff(${s.uid})">
          <td><strong style="color:var(--txt-0);">${this.esc(s.name || "Staff #" + s.uid)}</strong><div class="mono" style="font-size:9.5px;color:var(--txt-2);">#${s.uid} · ${this.esc(s.nation_name || "")}</div></td>
          <td><span class="badge">${this.esc(s.role_name || "Staff")}</span></td>
          <td style="color:var(--txt-1);">${this.esc(s.club_name || "Free Agent")}</td>
          <td class="mono"><span style="color:#34d399;font-weight:700;">${s.ca || 0}</span> / <span style="color:#22d3ee;">${s.pa || 0}</span></td>
        </tr>`;
      }).join("");
    }

    if (autoSelectFirst && this.staffRows.length > 0 && this.staffMode === "staff") {
      const keep = this.staffRows.find(r => r.uid === this.selectedStaffUid);
      await this.selectStaff(keep ? keep.uid : this.staffRows[0].uid);
    }
  },

  async selectStaff(uid) {
    this.selectedStaffUid = Number(uid);
    this.staffMode = "staff";
    document.getElementById("btn-mode-staff")?.classList.add("btn-amber");
    document.getElementById("btn-mode-dof")?.classList.remove("btn-amber");
    document.querySelectorAll("#staff-tbody tr").forEach(tr => {
      tr.classList.toggle("selected", Number(tr.getAttribute("data-uid")) === this.selectedStaffUid);
    });
    this.staffDetail = await this.apiGet(`/api/staff-detail?uid=${this.selectedStaffUid}`);
    this.renderStaffInspector();
  },

  toggleStaffRawScale() {
    this.staffRawScale = !this.staffRawScale;
    this.renderStaffInspector();
  },

  recalcLiveCoachStars() {
    if (!this.staffDetail) return;
    const b = this.staffDetail.block40_20 || {};
    const det = Number(b.determination || 10);
    const lod = Number(b.level_of_discipline || 10);
    const mot = Number(b.motivating || 10);
    const ddb = (det + lod + mot) * 2;
    const fit = Number(b.fitness || 10);
    const gk_ss = Number(b.goalkeeper_shot_stopping || b.goalkeeping || 10);
    const gk_hd = Number(b.goalkeeper_handling || b.goalkeeping || 10);
    const gk_ds = Number(b.goalkeeper_distribution || b.technical || 10);
    const dfn = Number(b.defending || 10);
    const att = Number(b.attacking || 10);
    const tac = Number(b.tactical || 10);
    const tec = Number(b.technical || 10);
    const men = Number(b.mental || 10);

    const toStar = (sc) => {
      if (sc >= 270) return 5.0;
      if (sc >= 240) return 4.5;
      if (sc >= 210) return 4.0;
      if (sc >= 180) return 3.5;
      if (sc >= 150) return 3.0;
      if (sc >= 120) return 2.5;
      if (sc >= 90) return 2.0;
      if (sc >= 60) return 1.5;
      if (sc >= 30) return 1.0;
      return 0.5;
    };

    const cs = this.staffDetail.coach_stars || {};
    const upd = (k, sc) => {
      if (cs[k]) { cs[k].ddb = ddb; cs[k].score_300 = sc; cs[k].stars = toStar(sc); }
    };
    upd("fitness_strength", fit * 9 + ddb);
    upd("fitness_quickness", fit * 9 + ddb);
    upd("gk_shot_stopping", gk_ss * 9 + ddb);
    upd("gk_handling", gk_hd * 6 + gk_ds * 3 + ddb);
    upd("defending_tactical", dfn * 6 + tac * 3 + ddb);
    upd("defending_technical", dfn * 6 + tec * 3 + ddb);
    upd("attacking_tactical", att * 6 + tac * 3 + ddb);
    upd("attacking_technical", att * 6 + tec * 3 + ddb);
    upd("possession_tactical", men * 6 + tac * 3 + ddb);
    upd("possession_technical", men * 6 + tec * 3 + ddb);

    const starBox = document.getElementById("live-coach-stars-box");
    if (starBox) starBox.innerHTML = this.buildCoachStarsHtml(cs);
  },

  buildCoachStarsHtml(cs) {
    return Object.values(cs || {}).map(c => {
      const lbl = this.uiLang === "tr" ? c.tr : c.en;
      const col = c.stars >= 4.5 ? "#34d399" : (c.stars >= 3.5 ? "#fbbf24" : "#94a3b8");
      return `<div class="f-cell">
        <div class="f-lbl"><span>${this.esc(lbl)}</span><span class="mono" style="color:var(--txt-2);">${c.score_300}/300 (DDB:${c.ddb})</span></div>
        <div class="mono" style="font-size:13px;font-weight:700;color:${col};">${c.stars.toFixed(1)} STAR <span style="font-size:9.5px;color:var(--txt-2);font-weight:400;">(${this.esc(c.formula)})</span></div>
      </div>`;
    }).join("");
  },

  renderStaffInspector() {
    const box = document.getElementById("staff-inspector");
    if (!box || !this.staffDetail) return;
    const d = this.staffDetail;
    const s = d.summary || {};
    const uid = s.uid;
    const srcB40 = this.staffRawScale ? (d.block40_raw || {}) : (d.block40_20 || {});
    const maxB = this.staffRawScale ? 100 : 20;
    const rolesCat = (this.overview && this.overview.staff_roles_catalog) || [];
    const roleOpts = rolesCat.map(r => `<option value="${r.code}" ${r.code === s.role_code_r4 ? 'selected' : ''}>[${r.code}] ${this.esc(this.uiLang === 'tr' ? r.tr : r.en)}</option>`).join("");

    const b40Keys = Object.keys(d.block40_20 || {});
    const b40Rows = b40Keys.map(k => {
      const val = srcB40[k] !== undefined ? srcB40[k] : (this.staffRawScale ? 50 : 10);
      const isDdb = (k === "determination" || k === "level_of_discipline" || k === "motivating");
      return `<div class="attr-row">
        <span class="attr-name">${this.esc(this.termStaffAttr(k))}</span>
        <span class="attr-badges">${isDdb ? '<span class="tag-0ca" title="DDB Core Multiplier (×2 in all Coach Star formulas)">DDB×2</span>' : ''}</span>
        <input type="number" min="1" max="${maxB}" value="${val}" class="attr-input ${this.attrTierClass(val, this.staffRawScale)}"
          onchange="WS.stageStaffAttr(${uid}, '${k}', this.value)">
      </div>`;
    }).join("");

    const prefCat = (this.overview && this.overview.staff_preference_fields) || [];
    const prefs = d.preferences || {};
    const prefRows = prefCat.map(([pk, trL, enL]) => {
      const val = prefs[pk] !== undefined ? prefs[pk] : 10;
      return `<div class="attr-row">
        <span class="attr-name">${this.esc(this.uiLang === "tr" ? trL : enL)}</span>
        <span></span>
        <input type="number" min="1" max="20" value="${val}" class="attr-input ${this.attrTierClass(val, false)}"
          onchange="WS.stageStaffPref(${uid}, '${pk}', this.value)">
      </div>`;
    }).join("");

    const persCat = (this.overview && this.overview.personality_fields) || [];
    const pers = d.personality || {};
    const persRows = persCat.map(([pk, trL, enL]) => {
      const val = pers[pk] !== undefined ? pers[pk] : 10;
      return `<div class="attr-row">
        <span class="attr-name">${this.esc(this.uiLang === "tr" ? trL : enL)}</span>
        <span></span>
        <input type="number" min="1" max="20" value="${val}" class="attr-input ${this.attrTierClass(val, false)}"
          onchange="WS.stageStaffPers(${uid}, '${pk}', this.value)">
      </div>`;
    }).join("");

    const codes = d.role_suitability_codes || {};
    const codeCells = Object.keys(codes).map(rk => `
      <div class="f-cell">
        <div class="f-lbl"><span>ROLE CAPABILITY ${rk.toUpperCase()}</span><span>0..20</span></div>
        <input type="number" min="0" max="255" value="${codes[rk] || 0}" class="f-ctrl" onchange="WS.stageStaffCode(${uid}, '${rk}', this.value)">
      </div>
    `).join("");

    box.innerHTML = `
      <div class="insp-header">
        <div class="insp-title-block">
          <div class="insp-title-row">
            <span class="insp-name">${this.esc(s.name || "Staff #" + uid)}</span>
            <span class="badge badge-amber">${this.esc(s.role_name)} (r4=${s.role_code_r4})</span>
          </div>
          <div class="insp-sub">
            <span>UID: <strong class="mono">${uid}</strong></span> ·
            <span>${this.esc(s.nation_name || "")}</span> ·
            <span>${this.esc(s.club_name || "Free Agent")} (UID:${s.club_uid || 0})</span> ·
            <span>${s.age || 0}y (${this.esc(s.birth_date || "")})</span>
          </div>
        </div>
        <div style="display:flex;gap:6px;">
          <button class="btn btn-xs ${this.staffRawScale ? 'btn-cyan' : ''}" onclick="WS.toggleStaffRawScale()">
            SCALE: ${this.staffRawScale ? "1..100 RAW" : "1..20 DISPLAY"}
          </button>
          <button class="btn btn-xs btn-emerald" onclick="WS.commitSaveEdits({staff_uid:${uid}, max_out_staff:true})">MAX OUT STAFF (200/20)</button>
        </div>
      </div>

      <div class="insp-body">
        <div class="panel-box" style="margin-bottom:8px;">
          <div class="panel-head"><span>LIVE COACH TRAINING STAR CALCULATOR (0.5 STAR .. 5.0 STAR VIA DDB = (DET+DISC+MOT)x2)</span><span>270+ PTS = 5.0 STAR</span></div>
          <div class="panel-content">
            <div id="live-coach-stars-box" class="field-grid">${this.buildCoachStarsHtml(d.coach_stars)}</div>
          </div>
        </div>

        <div class="panel-box" style="margin-bottom:8px;">
          <div class="panel-head"><span>STAFF IDENTITY, ROLE (R4..R12) & CONTRACT</span><span>IN-PLACE EDIT</span></div>
          <div class="panel-content">
            <div class="field-grid">
              <div class="f-cell"><div class="f-lbl"><span>CURRENT ABILITY (CA)</span></div><input type="number" min="1" max="200" value="${s.ca || 0}" class="f-ctrl" onchange="WS.stageStaffField(${uid}, 'ca', this.value)"></div>
              <div class="f-cell"><div class="f-lbl"><span>POTENTIAL ABILITY (PA)</span></div><input type="number" min="1" max="200" value="${s.pa || 0}" class="f-ctrl" onchange="WS.stageStaffField(${uid}, 'pa', this.value)"></div>
              <div class="f-cell"><div class="f-lbl"><span>PRIMARY ROLE (R4)</span></div><select class="f-ctrl" onchange="WS.stageStaffField(${uid}, 'role_r4', this.value)">${roleOpts}</select></div>
              <div class="f-cell"><div class="f-lbl"><span>WEEKLY WAGE (€)</span></div><input type="number" min="0" value="${s.wage || 0}" class="f-ctrl" onchange="WS.stageStaffField(${uid}, 'wage', this.value)"></div>
              <div class="f-cell"><div class="f-lbl"><span>CONTRACT START</span></div><input type="text" value="${this.esc(s.contract_start || '')}" class="f-ctrl" onchange="WS.stageStaffField(${uid}, 'contract_start', this.value)"></div>
              <div class="f-cell"><div class="f-lbl"><span>CONTRACT END</span></div><input type="text" value="${this.esc(s.contract_end || '')}" class="f-ctrl" onchange="WS.stageStaffField(${uid}, 'contract_end', this.value)"></div>
              <div class="f-cell"><div class="f-lbl"><span>BIRTH DATE</span></div><input type="text" value="${this.esc(s.birth_date || '')}" class="f-ctrl" onchange="WS.stageStaffField(${uid}, 'birth_date', this.value)"></div>
              <div class="f-cell"><div class="f-lbl"><span>TEAM ID</span></div><input type="number" value="${s.team_id || 0}" class="f-ctrl" onchange="WS.stageStaffField(${uid}, 'team_id', this.value)"></div>
              ${codeCells}
            </div>
          </div>
        </div>

        <div class="tech-grid-3">
          <div class="panel-box">
            <div class="panel-head"><span>26 BLOCK_40 ATTRIBUTES (COACHING / SCOUTING / MEDICAL)</span><span>1..${maxB}</span></div>
            <div class="panel-content">${b40Rows}</div>
          </div>
          <div class="panel-box">
            <div class="panel-head"><span>14 TACTICAL & MANAGEMENT PREFERENCES</span><span>1..20</span></div>
            <div class="panel-content">${prefRows}</div>
          </div>
          <div class="panel-box">
            <div class="panel-head"><span>8 STAFF PERSONALITY ATTRIBUTES</span><span>1..20</span></div>
            <div class="panel-content">${persRows}</div>
          </div>
        </div>
      </div>
    `;
  },

  async loadDofEngine(customClubUid = null) {
    const box = document.getElementById("staff-inspector");
    if (!box) return;
    const cUid = customClubUid || (this.overview && this.overview.active_save && this.overview.active_save.managed_club_uid) || "";
    this.setBusy(true, "RUNNING DIRECTOR OF FOOTBALL (DoF) SQUAD & RECRUITMENT ANALYZER...");
    try {
      this.dofData = await this.apiGet(`/api/dof?club_uid=${encodeURIComponent(cUid)}`);
      this.renderDofWorkspace();
      this.setBusy(false, "DoF RECRUITMENT ANALYSIS READY");
    } catch (err) {
      this.setBusy(false, "DoF ERROR");
      box.innerHTML = `<div style="padding:16px;color:var(--sig-crimson);">${this.esc(err.message)}</div>`;
    }
  },

  renderDofWorkspace() {
    const box = document.getElementById("staff-inspector");
    if (!box || !this.dofData) return;
    const d = this.dofData;
    const club = d.club || {};
    const sa = d.squad_analysis || {};
    const lines = sa.position_lines || {};
    const targets = d.transfer_targets_by_weak_line || {};
    const coaches = (d.head_coach_recruitment && d.head_coach_recruitment.top_candidates) || [];

    const lineRows = Object.entries(lines).map(([lk, lv]) => `
      <tr>
        <td class="mono"><strong>${this.esc(lk)}</strong></td>
        <td class="mono">${lv.count || 0}</td>
        <td class="mono" style="color:#34d399;">${lv.best_ca || 0}</td>
        <td class="mono">${lv.starter_avg_ca || 0}</td>
        <td>${this.esc(lv.best_player || "—")}</td>
      </tr>
    `).join("");

    const targetBlocks = Object.entries(targets).map(([lk, grp]) => {
      const buyList = (grp.realistic_immediate_upgrades || []).slice(0, 5).map(t => `
        <tr onclick="WS.switchModule('players');WS.selectPlayer(${t.uid});">
          <td><strong>${this.esc(t.name)}</strong> (${t.age}y)</td>
          <td>${this.esc(t.club || "Free")}</td>
          <td class="mono">${t.ca}/${t.pa}</td>
          <td class="mono">${this.fmtMoney(t.transfer_value)}</td>
        </tr>
      `).join("");
      return `<div class="panel-box">
        <div class="panel-head"><span>WEAK LINE TARGETS: ${this.esc(lk)}</span><span>CLICK TO INSPECT</span></div>
        <div class="panel-content">
          <table class="data-grid">
            <thead><tr><th>PLAYER</th><th>CLUB</th><th style="width:65px;">CA/PA</th><th style="width:80px;">VALUE</th></tr></thead>
            <tbody>${buyList || '<tr><td colspan="4">No targets</td></tr>'}</tbody>
          </table>
        </div>
      </div>`;
    }).join("");

    const coachRows = coaches.slice(0, 12).map(c => `
      <tr>
        <td><strong>${this.esc(c.name)}</strong> (${c.age || 0}y)</td>
        <td>${this.esc(c.club_name || "Unemployed")}</td>
        <td class="mono">${c.ca || 0}/${c.pa || 0}</td>
        <td class="mono" style="color:var(--sig-amber);">${c.composite_head_coach_score_100 || c.tactical_score || 0}</td>
        <td><button class="btn btn-xs btn-emerald" onclick="WS.hireDofCoach(${c.uid}, ${club.uid})">HIRE COACH</button></td>
      </tr>
    `).join("");

    box.innerHTML = `
      <div class="insp-header">
        <div class="insp-title-block">
          <div class="insp-title-row">
            <span class="insp-name">DoF RECRUITMENT & SQUAD ENGINE // ${this.esc(club.name || "")}</span>
            <span class="badge badge-cyan mono">UID: ${club.uid}</span>
          </div>
          <div class="insp-sub">
            <span>Balance: <strong>${this.fmtMoney(club.balance)}</strong></span> ·
            <span>Transfer Budget: <strong style="color:#34d399;">${this.fmtMoney(club.transfer_budget_remaining)}</strong></span> ·
            <span>Weakest Lines: <strong style="color:var(--sig-amber);">${this.esc((sa.weakest_3_lines || []).join(", "))}</strong></span>
          </div>
        </div>
        <div style="display:flex;gap:6px;align-items:center;">
          <input id="dof-club-input" type="number" class="f-input mono" style="width:95px;" value="${club.uid || ''}" placeholder="Club UID">
          <button class="btn btn-xs btn-amber" onclick="WS.loadDofEngine(document.getElementById('dof-club-input').value)">ANALYZE CLUB</button>
        </div>
      </div>
      <div class="insp-body">
        <div class="tech-grid-2" style="margin-bottom:8px;">
          <div class="panel-box">
            <div class="panel-head"><span>SQUAD DEPTH & POSITION LINE TELEMETRY</span><span>${sa.squad_size || 0} PLAYERS</span></div>
            <div class="panel-content">
              <table class="data-grid">
                <thead><tr><th style="width:65px;">LINE</th><th style="width:55px;">COUNT</th><th style="width:65px;">BEST CA</th><th style="width:75px;">AVG CA</th><th>KEY PLAYER</th></tr></thead>
                <tbody>${lineRows}</tbody>
              </table>
            </div>
          </div>
          <div class="panel-box">
            <div class="panel-head"><span>HEAD COACH / MANAGER CANDIDATES & 1-CLICK HIRE</span><span>IN-PLACE APPOINTMENT</span></div>
            <div class="panel-content">
              <table class="data-grid">
                <thead><tr><th>COACH</th><th>CURRENT CLUB</th><th style="width:65px;">CA/PA</th><th style="width:65px;">SCORE</th><th style="width:85px;">ACTION</th></tr></thead>
                <tbody>${coachRows}</tbody>
              </table>
            </div>
          </div>
        </div>
        <div class="tech-grid-3">${targetBlocks}</div>
      </div>
    `;
  },

  async hireDofCoach(coachUid, clubUid) {
    this.setBusy(true, `APPOINTING HEAD COACH UID ${coachUid} TO CLUB ${clubUid}...`);
    try {
      const res = await this.apiPost("/api/dof-hire", { coach: coachUid, club_uid: clubUid, years: 3 });
      this.toast(`Head Coach Appointed -> Saved to ${res.active_save ? res.active_save.file : '_DoF.fm'}`);
      await this.loadDofEngine(clubUid);
    } catch (err) {
      this.setBusy(false, "HIRE FAILED");
      this.toast(err.message, true);
    }
  },

  /* =========================================================================
     MODULE 03: CLUBS, FINANCES, ENRICHED FACILITIES & STADIUMS
     ========================================================================= */
  setClubPaneMode(mode) {
    this.clubPaneMode = mode;
    document.getElementById("btn-c-mode-clubs")?.classList.toggle("btn-amber", mode === "clubs");
    document.getElementById("btn-c-mode-stadiums")?.classList.toggle("btn-amber", mode === "stadiums");
    this.loadClubsOrStadiums();
  },

  debounceClubsOrStadiums() {
    clearTimeout(this._clubTimer);
    this._clubTimer = setTimeout(() => this.loadClubsOrStadiums(), 120);
  },

  async selectManagedClub() {
    this.clubPaneMode = "clubs";
    const mUid = (this.overview && this.overview.active_save && this.overview.active_save.managed_club_uid) || 1871;
    await this.loadClubsOrStadiums(false);
    await this.selectClub(mUid);
  },

  async loadClubsOrStadiums(autoSelectFirst = true) {
    const q = (document.getElementById("cf-q")?.value || "").trim();
    const sortBy = document.getElementById("cf-sort")?.value || "reputation";
    const thead = document.getElementById("clubs-thead");
    const tbody = document.getElementById("clubs-tbody");
    const meta = document.getElementById("clubs-grid-meta");

    if (this.clubPaneMode === "stadiums") {
      const res = await this.apiGet(`/api/stadiums?q=${encodeURIComponent(q)}&limit=300`);
      this.stadiumsRows = res.rows || [];
      if (meta) meta.textContent = `${this.fmtNum(res.total)} STADIUMS`;
      if (thead) {
        thead.innerHTML = `<tr><th style="width:175px;">STADIUM</th><th>OWNER / HOME CLUB</th><th style="width:75px;">CAPACITY</th><th style="width:75px;">ALL-SEAT</th></tr>`;
      }
      if (tbody) {
        tbody.innerHTML = this.stadiumsRows.map(s => {
          const sel = s.uid === this.selectedStadiumUid ? "selected" : "";
          return `<tr class="${sel}" onclick="WS.selectStadium(${s.uid})">
            <td><strong>${this.esc(s.name)}</strong><div class="mono" style="font-size:9.5px;color:var(--txt-2);">#${s.uid}</div></td>
            <td>${this.esc(s.owner_club_name || (s.home_club_names || [])[0] || "Council")}</td>
            <td class="mono">${this.fmtNum(s.capacity)}</td>
            <td class="mono" style="color:#34d399;">${this.fmtNum(s.all_seater_capacity)}</td>
          </tr>`;
        }).join("");
      }
      if (autoSelectFirst && this.stadiumsRows.length > 0) {
        this.selectStadium(this.stadiumsRows[0].uid);
      }
      return;
    }

    const res = await this.apiGet(`/api/clubs?q=${encodeURIComponent(q)}&sort_by=${sortBy}&limit=300`);
    this.clubsRows = res.rows || [];
    if (meta) meta.textContent = `${this.fmtNum(res.total)} CLUBS`;
    if (thead) {
      thead.innerHTML = `<tr><th style="width:160px;">CLUB</th><th style="width:75px;">NATION</th><th style="width:52px;">REP</th><th style="width:85px;text-align:right;">BALANCE</th><th style="width:85px;text-align:right;">TR. BUDGET</th></tr>`;
    }
    if (tbody) {
      tbody.innerHTML = this.clubsRows.map(c => {
        const sel = c.uid === this.selectedClubUid ? "selected" : "";
        return `<tr class="${sel}" data-uid="${c.uid}" onclick="WS.selectClub(${c.uid})">
          <td><strong>${this.esc(c.name)}</strong><div class="mono" style="font-size:9.5px;color:var(--txt-2);">#${c.uid} · ${this.esc(c.city_name || "")}</div></td>
          <td>${this.esc(c.nation_name)}</td>
          <td class="mono" style="color:var(--sig-amber);">${c.reputation}</td>
          <td class="mono" style="text-align:right;color:${c.balance >= 0 ? '#34d399' : '#f87171'};">${this.fmtMoney(c.balance)}</td>
          <td class="mono" style="text-align:right;color:#22d3ee;">${this.fmtMoney(c.transfer_budget)}</td>
        </tr>`;
      }).join("");
    }
    if (autoSelectFirst && this.clubsRows.length > 0) {
      const keep = this.clubsRows.find(r => r.uid === this.selectedClubUid);
      await this.selectClub(keep ? keep.uid : this.clubsRows[0].uid);
    }
  },

  async selectClub(uid) {
    this.selectedClubUid = Number(uid);
    document.querySelectorAll("#clubs-tbody tr").forEach(tr => {
      tr.classList.toggle("selected", Number(tr.getAttribute("data-uid")) === this.selectedClubUid);
    });
    this.clubDetail = await this.apiGet(`/api/club-detail?uid=${this.selectedClubUid}`);
    this.renderClubInspector();
  },

  applyFinancePreset(uid, mode) {
    if (mode === "boost50") {
      this.stageClubField(uid, "balance", 150000000);
      this.stageClubField(uid, "transfer_budget", 80000000);
      this.stageClubField(uid, "transfer_budget_allocated", 80000000);
      this.stageClubField(uid, "wage_budget", 3500000);
    } else if (mode === "tycoon") {
      this.stageClubField(uid, "balance", 950000000);
      this.stageClubField(uid, "transfer_budget", 500000000);
      this.stageClubField(uid, "transfer_budget_allocated", 500000000);
      this.stageClubField(uid, "wage_budget", 12000000);
      this.stageClubField(uid, "corporate_facilities", 20);
    }
    this.commitSaveEdits();
  },

  renderClubInspector() {
    const box = document.getElementById("club-inspector");
    if (!box || !this.clubDetail) return;
    const c = this.clubDetail.club || {};
    const uid = c.uid;
    const fe = this.clubDetail.facilities_enriched || {};
    const st = this.clubDetail.stadium || null;
    const spList = this.clubDetail.sponsorships || [];
    const fSeries = this.clubDetail.finance_series || [];

    const spRows = spList.map(sp => `
      <tr>
        <td class="mono">#${sp.index} (Kind:${sp.kind})</td>
        <td><input type="text" value="${this.esc(sp.start)}" class="f-input mono" style="width:95px;" onchange="WS.stageClubSponsor(${uid}, ${sp.index}, 'start_date', this.value)"></td>
        <td><input type="text" value="${this.esc(sp.end)}" class="f-input mono" style="width:95px;" onchange="WS.stageClubSponsor(${uid}, ${sp.index}, 'end_date', this.value)"></td>
        <td><input type="number" value="${sp.total_value || 0}" class="f-input mono" style="width:125px;" onchange="WS.stageClubSponsor(${uid}, ${sp.index}, 'total_value', this.value)"></td>
        <td><input type="number" value="${sp.annual_value || 0}" class="f-input mono" style="width:125px;" onchange="WS.stageClubSponsor(${uid}, ${sp.index}, 'annual_value', this.value)"></td>
      </tr>
    `).join("") || `<tr><td colspan="5" style="color:var(--txt-2);padding:6px;">No sponsorship records found for this club.</td></tr>`;

    const sqRows = (this.clubDetail.squad || []).slice(0, 25).map(p => `
      <tr onclick="WS.switchModule('players');WS.selectPlayer(${p.uid});">
        <td><strong>${this.esc(p.name)}</strong></td>
        <td class="mono">${this.esc(p.best_pos)}</td>
        <td class="mono">${p.age}</td>
        <td class="mono" style="color:#34d399;">${p.ca}/${p.pa}</td>
        <td class="mono">${this.fmtMoney(p.wage)}</td>
      </tr>
    `).join("");

    box.innerHTML = `
      <div class="insp-header">
        <div class="insp-title-block">
          <div class="insp-title-row">
            <span class="insp-name">${this.esc(c.name)} (${this.esc(c.short_name)})</span>
            <span class="badge badge-amber mono">REP: ${c.reputation}</span>
            ${st ? `<button class="btn btn-xs btn-cyan" onclick="WS.openClubStadium(${st.uid})">STADIUM: ${this.esc(st.name)} (${this.fmtNum(st.all_seater_capacity)})</button>` : ""}
          </div>
          <div class="insp-sub">
            <span>UID: <strong class="mono">${uid}</strong> (DB:${c.unique_id})</span> ·
            <span>${this.esc(c.nation_name)} (ID:${c.nation_id})</span> ·
            <span>City: ${this.esc(c.city_name || "#" + c.city_id)}</span> ·
            <span>Last Pos: ${c.last_league_position || "—"}</span>
          </div>
        </div>
        <div style="display:flex;gap:6px;">
          <button class="btn btn-xs btn-cyan" onclick="WS.applyFinancePreset(${uid}, 'boost50')">PRESET: +150M / +80M BDG</button>
          <button class="btn btn-xs btn-emerald" onclick="WS.applyFinancePreset(${uid}, 'tycoon')">PRESET: TYCOON (950M / 500M)</button>
        </div>
      </div>

      <div class="insp-body">
        <div class="tech-grid-2" style="margin-bottom:8px;">
          <div class="panel-box">
            <div class="panel-head"><span>CLUB HEADER & 11 MONTHLY FINANCE CHAIN FIELDS</span><span>MONTHS TRACKED: ${fSeries.length}</span></div>
            <div class="panel-content">
              <div class="field-grid">
                <div class="f-cell"><div class="f-lbl"><span>CLUB FULL NAME</span></div><input type="text" value="${this.esc(c.name)}" class="f-ctrl" onchange="WS.stageClubField(${uid}, 'name', this.value)"></div>
                <div class="f-cell"><div class="f-lbl"><span>SHORT NAME</span></div><input type="text" value="${this.esc(c.short_name)}" class="f-ctrl" onchange="WS.stageClubField(${uid}, 'short_name', this.value)"></div>
                <div class="f-cell"><div class="f-lbl"><span>REPUTATION (0..10000)</span></div><input type="number" min="0" max="10000" value="${c.reputation}" class="f-ctrl" onchange="WS.stageClubField(${uid}, 'reputation', this.value)"></div>
                <div class="f-cell"><div class="f-lbl"><span>LAST LEAGUE POS</span></div><input type="number" min="1" max="99" value="${c.last_league_position || 1}" class="f-ctrl" onchange="WS.stageClubField(${uid}, 'last_league_position', this.value)"></div>
                <div class="f-cell"><div class="f-lbl"><span>NATION ID</span></div><input type="number" value="${c.nation_id || 0}" class="f-ctrl" onchange="WS.stageClubField(${uid}, 'nation_id', this.value)"></div>
                <div class="f-cell"><div class="f-lbl"><span>CITY ID</span></div><input type="number" value="${c.city_id || 0}" class="f-ctrl" onchange="WS.stageClubField(${uid}, 'city_id', this.value)"></div>
                <div class="f-cell"><div class="f-lbl"><span>BALANCE (€)</span></div><input type="number" value="${c.balance}" class="f-ctrl" style="color:#34d399;" onchange="WS.stageClubField(${uid}, 'balance', this.value)"></div>
                <div class="f-cell"><div class="f-lbl"><span>TRANSFER BUDGET REM (€)</span></div><input type="number" value="${c.transfer_budget}" class="f-ctrl" style="color:#22d3ee;" onchange="WS.stageClubField(${uid}, 'transfer_budget', this.value)"></div>
                <div class="f-cell"><div class="f-lbl"><span>TRANSFER BUDGET ALLOC (€)</span></div><input type="number" value="${c.transfer_budget_allocated}" class="f-ctrl" onchange="WS.stageClubField(${uid}, 'transfer_budget_allocated', this.value)"></div>
                <div class="f-cell"><div class="f-lbl"><span>WEEKLY WAGE BUDGET (€)</span></div><input type="number" value="${c.wage_budget}" class="f-ctrl" onchange="WS.stageClubField(${uid}, 'wage_budget', this.value)"></div>
                <div class="f-cell"><div class="f-lbl"><span>WEEKLY WAGE PAYROLL (€)</span></div><input type="number" value="${c.wage_payroll}" class="f-ctrl" onchange="WS.stageClubField(${uid}, 'wage_payroll', this.value)"></div>
                <div class="f-cell"><div class="f-lbl"><span>NET TRANSFERS (€)</span></div><input type="number" value="${c.net_transfers}" class="f-ctrl" onchange="WS.stageClubField(${uid}, 'net_transfers', this.value)"></div>
                <div class="f-cell"><div class="f-lbl"><span>TOTAL INCOME (€)</span></div><input type="number" value="${c.total_income}" class="f-ctrl" onchange="WS.stageClubField(${uid}, 'total_income', this.value)"></div>
                <div class="f-cell"><div class="f-lbl"><span>TOTAL EXPENDITURE (€)</span></div><input type="number" value="${c.total_expenditure}" class="f-ctrl" onchange="WS.stageClubField(${uid}, 'total_expenditure', this.value)"></div>
              </div>
            </div>
          </div>

          <div class="panel-box">
            <div class="panel-head"><span>POST-FINANCE ENRICHED FACILITIES & ATTENDANCE (+33 / +41 / +45 / +49) + SPONSORS</span></div>
            <div class="panel-content">
              <div class="field-grid" style="margin-bottom:10px;">
                <div class="f-cell"><div class="f-lbl"><span>CORPORATE FACILITIES</span><span>1..20</span></div><input type="number" min="1" max="20" value="${c.corporate_facilities || fe.corporate_facilities_1_20 || 10}" class="f-ctrl" onchange="WS.stageClubField(${uid}, 'corporate_facilities', this.value)"></div>
                <div class="f-cell"><div class="f-lbl"><span>COMMERCIAL / FANBASE (+33)</span><span>UINT32</span></div><input type="number" value="${c.commercial_or_fanbase_index_33 || fe.commercial_or_fanbase_index_33 || 0}" class="f-ctrl" onchange="WS.stageClubField(${uid}, 'commercial_or_fanbase_index_33', this.value)"></div>
                <div class="f-cell"><div class="f-lbl"><span>BASE / SEASON TICKET (+41)</span><span>ATTENDANCE</span></div><input type="number" value="${c.season_ticket_or_base_attendance_41 || fe.season_ticket_or_base_attendance_41 || 0}" class="f-ctrl" onchange="WS.stageClubField(${uid}, 'season_ticket_or_base_attendance_41', this.value)"></div>
                <div class="f-cell"><div class="f-lbl"><span>AVG / EXPECTED ATT. (+45)</span><span>ATTENDANCE</span></div><input type="number" value="${c.expected_or_avg_attendance_45 || fe.expected_or_avg_attendance_45 || 0}" class="f-ctrl" onchange="WS.stageClubField(${uid}, 'expected_or_avg_attendance_45', this.value)"></div>
                <div class="f-cell"><div class="f-lbl"><span>FACILITY BLOCK TAG (+49)</span><span>BYTE</span></div><input type="number" min="0" max="255" value="${c.facility_block_tag_49 || fe.facility_block_tag_49 || 0}" class="f-ctrl" onchange="WS.stageClubField(${uid}, 'facility_block_tag_49', this.value)"></div>
              </div>
              <div class="ctx-label" style="margin-bottom:5px;color:var(--sig-amber);">SPONSORSHIP DEALS (${spList.length})</div>
              <table class="data-grid">
                <thead><tr><th style="width:90px;">SLOT</th><th>START</th><th>END</th><th>TOTAL (€)</th><th>ANNUAL (€)</th></tr></thead>
                <tbody>${spRows}</tbody>
              </table>
            </div>
          </div>
        </div>

        <div class="panel-box">
          <div class="panel-head"><span>CLUB SQUAD PLAYERS (CLICK ANY ROW TO JUMP TO PLAYER INSPECTOR)</span><span>TOP 25</span></div>
          <div class="panel-content">
            <table class="data-grid">
              <thead><tr><th>PLAYER</th><th style="width:65px;">POS</th><th style="width:55px;">AGE</th><th style="width:80px;">CA/PA</th><th style="width:100px;">WAGE</th></tr></thead>
              <tbody>${sqRows}</tbody>
            </table>
          </div>
        </div>
      </div>
    `;
  },

  stageClubSponsor(clubUid, index, field, val) {
    this.pendingEdits.club_uid = Number(clubUid);
    if (!this.pendingEdits.sponsorship_updates) this.pendingEdits.sponsorship_updates = [];
    let item = this.pendingEdits.sponsorship_updates.find(x => x.index === index);
    if (!item) {
      item = { index: Number(index) };
      this.pendingEdits.sponsorship_updates.push(item);
    }
    item[field] = field.includes("value") ? Number(val) : val;
    this._bumpDirty();
  },

  openClubStadium(stUid) {
    if (!this.clubDetail || !this.clubDetail.stadium) return;
    this.selectedStadiumUid = stUid;
    this.renderStadiumInspector(this.clubDetail.stadium);
  },

  selectStadium(stUid) {
    this.selectedStadiumUid = Number(stUid);
    const st = this.stadiumsRows.find(s => s.uid === this.selectedStadiumUid);
    if (st) this.renderStadiumInspector(st);
  },

  renderStadiumInspector(st) {
    const box = document.getElementById("club-inspector");
    if (!box || !st) return;
    const uid = st.uid;
    box.innerHTML = `
      <div class="insp-header">
        <div class="insp-title-block">
          <div class="insp-title-row">
            <span class="insp-name">STADIUM // ${this.esc(st.name)}</span>
            <span class="badge badge-cyan mono">UID: ${uid}</span>
          </div>
          <div class="insp-sub">
            <span>Owner Club: ${this.esc(st.owner_club_name || "Council")} (UID:${st.owner_club_uid || 0})</span> ·
            <span>Home Clubs: ${this.esc((st.home_club_names || []).join(", ") || "—")}</span>
          </div>
        </div>
        ${this.selectedClubUid ? `<button class="btn btn-xs" onclick="WS.renderClubInspector()">BACK TO CLUB</button>` : ""}
      </div>
      <div class="insp-body">
        <div class="panel-box">
          <div class="panel-head"><span>14-FIELD STADIUM CAPACITY, DATES & PITCH DIMENSIONS (DECIMETRES: 1050 = 105.0m)</span><span>GAME_DB STADIUM TABLE</span></div>
          <div class="panel-content">
            <div class="field-grid">
              <div class="f-cell"><div class="f-lbl"><span>INLINE STADIUM NAME</span></div><input type="text" value="${this.esc(st.inline_name || st.name)}" class="f-ctrl" onchange="WS.stageStadiumField(${uid}, 'name', this.value)"></div>
              <div class="f-cell"><div class="f-lbl"><span>TOTAL CAPACITY</span></div><input type="number" min="0" value="${st.raw_capacity || st.capacity}" class="f-ctrl" onchange="WS.stageStadiumField(${uid}, 'capacity', this.value)"></div>
              <div class="f-cell"><div class="f-lbl"><span>ALL-SEATER CAPACITY</span></div><input type="number" min="0" value="${st.all_seater_capacity}" class="f-ctrl" style="color:#34d399;" onchange="WS.stageStadiumField(${uid}, 'all_seater_capacity', this.value)"></div>
              <div class="f-cell"><div class="f-lbl"><span>EXPANSION CAPACITY</span></div><input type="number" min="0" value="${st.expansion_capacity}" class="f-ctrl" style="color:#22d3ee;" onchange="WS.stageStadiumField(${uid}, 'expansion_capacity', this.value)"></div>
              <div class="f-cell"><div class="f-lbl"><span>OWNER CLUB UID</span></div><input type="number" value="${st.owner_club_uid || 0}" class="f-ctrl" onchange="WS.stageStadiumField(${uid}, 'owner_club_uid', this.value)"></div>
              <div class="f-cell"><div class="f-lbl"><span>BUILT DATE</span></div><input type="text" value="${this.esc(st.built_date)}" class="f-ctrl" onchange="WS.stageStadiumField(${uid}, 'built_date', this.value)"></div>
              <div class="f-cell"><div class="f-lbl"><span>REBUILT DATE</span></div><input type="text" value="${this.esc(st.rebuilt_date)}" class="f-ctrl" onchange="WS.stageStadiumField(${uid}, 'rebuilt_date', this.value)"></div>
              <div class="f-cell"><div class="f-lbl"><span>PITCH LENGTH (DM)</span></div><input type="number" value="${st.pitch_length_dm || 1050}" class="f-ctrl" onchange="WS.stageStadiumField(${uid}, 'pitch_length_dm', this.value)"></div>
              <div class="f-cell"><div class="f-lbl"><span>PITCH WIDTH (DM)</span></div><input type="number" value="${st.pitch_width_dm || 680}" class="f-ctrl" onchange="WS.stageStadiumField(${uid}, 'pitch_width_dm', this.value)"></div>
              <div class="f-cell"><div class="f-lbl"><span>MIN LENGTH (DM)</span></div><input type="number" value="${st.pitch_min_length_dm || 1000}" class="f-ctrl" onchange="WS.stageStadiumField(${uid}, 'pitch_min_length_dm', this.value)"></div>
              <div class="f-cell"><div class="f-lbl"><span>MIN WIDTH (DM)</span></div><input type="number" value="${st.pitch_min_width_dm || 640}" class="f-ctrl" onchange="WS.stageStadiumField(${uid}, 'pitch_min_width_dm', this.value)"></div>
              <div class="f-cell"><div class="f-lbl"><span>MAX LENGTH (DM)</span></div><input type="number" value="${st.pitch_max_length_dm || 1100}" class="f-ctrl" onchange="WS.stageStadiumField(${uid}, 'pitch_max_length_dm', this.value)"></div>
              <div class="f-cell"><div class="f-lbl"><span>MAX WIDTH (DM)</span></div><input type="number" value="${st.pitch_max_width_dm || 750}" class="f-ctrl" onchange="WS.stageStadiumField(${uid}, 'pitch_max_width_dm', this.value)"></div>
            </div>
          </div>
        </div>
      </div>
    `;
  },

  /* =========================================================================
     MODULE 04: TACTICS, LINEUP, TRAINING, LEAGUE TABLES & FIXTURES
     ========================================================================= */
  debounceTacticsGrid() {
    clearTimeout(this._tacticsTimer);
    this._tacticsTimer = setTimeout(() => this.loadTacticsSub(this.tacticsSub), 150);
  },

  reloadTacticsSub() {
    this.loadTacticsSub(this.tacticsSub);
  },

  async loadTacticsSub(sub) {
    this.tacticsSub = sub;
    ["tactics", "standings", "fixtures", "training", "rules"].forEach(k => {
      document.getElementById(`tmode-${k}`)?.classList.toggle("btn-amber", k === sub);
    });
    const q = (document.getElementById("tf-q")?.value || "").trim();
    const thead = document.getElementById("tactics-thead");
    const tbody = document.getElementById("tactics-tbody");
    const meta = document.getElementById("tactics-grid-meta");
    const lbl = document.getElementById("tactics-sub-label");
    if (lbl) lbl.textContent = sub.toUpperCase();

    if (sub === "tactics") {
      const [tacRes, linRes] = await Promise.all([
        this.apiGet(`/api/save-table?table=tactics&q=${encodeURIComponent(q)}&limit=100`),
        this.apiGet(`/api/save-table?table=tactics_lineup&limit=50`)
      ]);
      this.tacticsRows = tacRes.rows || [];
      this.lineupData = linRes.rows || [];
      if (meta) meta.textContent = `${this.tacticsRows.length} TACTICS`;
      if (thead) thead.innerHTML = `<tr><th style="width:45px;">#</th><th>TACTIC NAME</th><th>CLUB</th><th style="width:65px;">MENT.</th><th style="width:65px;">STYLE</th></tr>`;
      if (tbody) {
        tbody.innerHTML = this.tacticsRows.map((r, i) => `
          <tr onclick="WS.selectTacticItem(${i})">
            <td class="mono">#${i}</td>
            <td><strong>${this.esc(r.name || "Tactic #" + i)}</strong></td>
            <td>${this.esc(r.club_name || "Club #" + (r.club_uid || 0))}</td>
            <td class="mono">${r.mentality || 10}</td>
            <td class="mono">${this.esc(r.style_code || "—")}</td>
          </tr>
        `).join("");
      }
      this.selectTacticItem(0);
    } else if (sub === "standings") {
      const res = await this.apiGet(`/api/league-tables?q=${encodeURIComponent(q)}&limit=250`);
      this.tacticsRows = res.rows || [];
      if (meta) meta.textContent = `${res.total} LEAGUE TABLE ROWS`;
      if (thead) thead.innerHTML = `<tr><th style="width:42px;">POS</th><th>CLUB</th><th style="width:40px;">P</th><th style="width:65px;">W-D-L</th><th style="width:65px;">GF:GA</th><th style="width:48px;">PTS</th></tr>`;
      if (tbody) {
        tbody.innerHTML = this.tacticsRows.map((r, i) => {
          const tot = r.total || {};
          return `<tr onclick="WS.selectTacticItem(${i})">
            <td class="mono">#${r.position || (i + 1)}</td>
            <td><strong>${this.esc(r.club_name || "Team #" + r.team_id)}</strong><div class="mono" style="font-size:9.5px;color:var(--txt-2);">TeamID:${r.team_id}</div></td>
            <td class="mono">${tot.played || 0}</td>
            <td class="mono">${tot.won || 0}-${tot.drawn || 0}-${tot.lost || 0}</td>
            <td class="mono">${tot.goals_for || 0}:${tot.goals_against || 0}</td>
            <td class="mono" style="color:#34d399;font-weight:700;">${tot.points || 0}</td>
          </tr>`;
        }).join("");
      }
      if (this.tacticsRows.length > 0) this.selectTacticItem(0);
    } else if (sub === "fixtures") {
      const res = await this.apiGet(`/api/save-table?table=fixtures&q=${encodeURIComponent(q)}&limit=200`);
      this.tacticsRows = res.rows || [];
      if (meta) meta.textContent = `${res.total} FIXTURES`;
      if (thead) thead.innerHTML = `<tr><th style="width:82px;">DATE</th><th>HOME</th><th style="width:55px;">SCORE</th><th>AWAY</th></tr>`;
      if (tbody) {
        tbody.innerHTML = this.tacticsRows.map((r, i) => `
          <tr onclick="WS.selectTacticItem(${i})">
            <td class="mono">${this.esc(r.date || "")}</td>
            <td><strong>${this.esc(r.home_club_name || "Team " + r.home_team_id)}</strong></td>
            <td class="mono" style="color:var(--sig-amber);font-weight:700;">${r.played ? `${r.home_goals ?? 0} - ${r.away_goals ?? 0}` : "vs"}</td>
            <td><strong>${this.esc(r.away_club_name || "Team " + r.away_team_id)}</strong></td>
          </tr>
        `).join("");
      }
      if (this.tacticsRows.length > 0) this.selectTacticItem(0);
    } else if (sub === "training") {
      const [trRes, mnRes] = await Promise.all([
        this.apiGet(`/api/save-table?table=training&q=${encodeURIComponent(q)}&limit=100`),
        this.apiGet(`/api/save-table?table=mentoring&q=${encodeURIComponent(q)}&limit=100`)
      ]);
      this.tacticsRows = trRes.rows || [];
      this.mentoringRows = mnRes.rows || [];
      if (meta) meta.textContent = `${this.tacticsRows.length} TRAINING / ${this.mentoringRows.length} MENTORING`;
      if (thead) thead.innerHTML = `<tr><th>CLUB</th><th style="width:90px;">TEAM ID</th><th style="width:90px;">WEEKS</th></tr>`;
      if (tbody) {
        tbody.innerHTML = this.tacticsRows.map((r, i) => `
          <tr onclick="WS.selectTacticItem(${i})">
            <td><strong>${this.esc(r.club_name || "Club #" + r.club_uid)}</strong></td>
            <td class="mono">${r.team_id || 0}</td>
            <td class="mono">${(r.weeks || []).length} weeks</td>
          </tr>
        `).join("");
      }
      this.selectTacticItem(0);
    } else if (sub === "rules") {
      const [rlRes, twRes] = await Promise.all([
        this.apiGet(`/api/save-table?table=competition-rules&q=${encodeURIComponent(q)}&limit=100`),
        this.apiGet(`/api/save-table?table=transfer-windows&q=${encodeURIComponent(q)}&limit=100`)
      ]);
      this.tacticsRows = twRes.rows || [];
      this.compRulesRows = rlRes.rows || [];
      if (meta) meta.textContent = `${this.tacticsRows.length} TRANSFER WINDOWS / ${this.compRulesRows.length} COMP RULES`;
      if (thead) thead.innerHTML = `<tr><th style="width:55px;">IDX</th><th>START DAY/MO</th><th>END DAY/MO</th><th style="width:80px;">TYPE</th></tr>`;
      if (tbody) {
        tbody.innerHTML = this.tacticsRows.map((r, i) => `
          <tr onclick="WS.selectTacticItem(${i})">
            <td class="mono">#${i}</td>
            <td class="mono">${r.start_day}/${r.start_month} (+${r.start_season_year_offset || 0}y)</td>
            <td class="mono">${r.end_day}/${r.end_month} (+${r.end_season_year_offset || 0}y)</td>
            <td class="mono">Code:${r.window_type?.raw ?? r.window_type ?? 0}</td>
          </tr>
        `).join("");
      }
      this.selectTacticItem(0);
    }
  },

  selectTacticItem(idx) {
    this.selectedTacticIdx = idx;
    this.selectedTacticRow = this.tacticsRows[idx] || null;
    this.renderTacticsInspector();
  },

  renderTacticsInspector() {
    const box = document.getElementById("tactics-inspector");
    if (!box) return;
    const sub = this.tacticsSub;
    const r = this.selectedTacticRow || {};
    const idx = this.selectedTacticIdx || 0;

    if (sub === "tactics") {
      const linBlock = (this.lineupData && this.lineupData[0]) || { selected_players: [] };
      const xiRows = (linBlock.selected_players || []).map(sp => `
        <tr>
          <td class="mono">#${sp.order} (Slot ${sp.raw_selector_slot})</td>
          <td><strong>${this.esc(sp.player_name)}</strong> (UID:${sp.player_uid})</td>
          <td class="mono">${this.esc(sp.positions)}</td>
          <td class="mono">${sp.ca || 0}/${sp.pa || 0}</td>
          <td><input type="text" value="${sp.player_uid}" class="f-input mono" style="width:105px;" onchange="WS.stageGlobal('lineup_edit', {slot_index:${sp.raw_selector_slot}, player:this.value, team_block_index:0})"></td>
        </tr>
      `).join("");

      box.innerHTML = `
        <div class="insp-header">
          <div class="insp-title-block">
            <span class="insp-name">TACTICS & 26-SLOT STARTING XI / BENCH LINEUP EDITOR (TACTICS_MAN.DAT)</span>
            <span class="insp-sub">Selected Tactic #${idx}: ${this.esc(r.name || "Default")} · Club: ${this.esc(r.club_name || "")}</span>
          </div>
        </div>
        <div class="insp-body">
          <div class="panel-box" style="margin-bottom:8px;">
            <div class="panel-head"><span>TACTIC RECORD #${idx} PARAMETERS</span><span>IN-PLACE BINARY EDIT</span></div>
            <div class="panel-content">
              <div class="field-grid">
                <div class="f-cell"><div class="f-lbl"><span>TACTIC INDEX</span></div><input id="te-idx" type="number" value="${idx}" class="f-ctrl"></div>
                <div class="f-cell"><div class="f-lbl"><span>TACTIC NAME</span></div><input id="te-name" type="text" value="${this.esc(r.name || '')}" class="f-ctrl"></div>
                <div class="f-cell"><div class="f-lbl"><span>MENTALITY (1..20)</span></div><input id="te-ment" type="number" min="1" max="20" value="${r.mentality || 10}" class="f-ctrl"></div>
                <div class="f-cell"><div class="f-lbl"><span>STYLE CODE (4 CHARS)</span></div><input id="te-style" type="text" maxlength="4" value="${this.esc(r.style_code || '')}" class="f-ctrl"></div>
              </div>
              <button class="btn btn-xs btn-amber" style="margin-top:8px;" onclick="WS.stageGlobal('tactic_edit', {tactic_index:Number(document.getElementById('te-idx').value), name:document.getElementById('te-name').value, mentality:Number(document.getElementById('te-ment').value), style_code:document.getElementById('te-style').value});WS.toast('Tactic edit staged');">STAGE TACTIC EDIT</button>
            </div>
          </div>

          <div class="panel-box">
            <div class="panel-head"><span>MANAGED CLUB STARTING XI & BENCH LINEUP SELECTORS (${(linBlock.selected_players || []).length} SLOTS)</span><span>CHANGE UID TO SWAP PLAYER</span></div>
            <div class="panel-content">
              <table class="data-grid">
                <thead><tr><th style="width:120px;">SLOT</th><th>PLAYER</th><th style="width:90px;">POS</th><th style="width:70px;">CA/PA</th><th style="width:120px;">NEW PLAYER UID</th></tr></thead>
                <tbody>${xiRows}</tbody>
              </table>
            </div>
          </div>
        </div>
      `;
    } else if (sub === "standings") {
      const tot = r.total || {};
      const hm = r.home || {};
      const aw = r.away || {};
      box.innerHTML = `
        <div class="insp-header">
          <div class="insp-title-block">
            <span class="insp-name">LEAGUE STANDINGS EDITOR // ${this.esc(r.club_name || "Team #" + r.team_id)}</span>
            <span class="insp-sub">Team ID: ${r.team_id} · Position: #${r.position || 1} · Automatically synchronizes Total = Home + Away</span>
          </div>
        </div>
        <div class="insp-body">
          <div class="panel-box">
            <div class="panel-head"><span>TOTAL / HOME / AWAY STANDINGS SPLITS</span><span>SPAN_REGION LEAGUE TABLE</span></div>
            <div class="panel-content">
              <div class="field-grid">
                <div class="f-cell"><div class="f-lbl"><span>TEAM ID</span></div><input id="lt-team" type="number" value="${r.team_id || 0}" class="f-ctrl"></div>
                <div class="f-cell"><div class="f-lbl"><span>TOTAL WON</span></div><input id="lt-w" type="number" value="${tot.won ?? 0}" class="f-ctrl"></div>
                <div class="f-cell"><div class="f-lbl"><span>TOTAL DRAWN</span></div><input id="lt-d" type="number" value="${tot.drawn ?? 0}" class="f-ctrl"></div>
                <div class="f-cell"><div class="f-lbl"><span>TOTAL LOST</span></div><input id="lt-l" type="number" value="${tot.lost ?? 0}" class="f-ctrl"></div>
                <div class="f-cell"><div class="f-lbl"><span>TOTAL GOALS FOR</span></div><input id="lt-gf" type="number" value="${tot.goals_for ?? 0}" class="f-ctrl"></div>
                <div class="f-cell"><div class="f-lbl"><span>TOTAL GOALS AGAINST</span></div><input id="lt-ga" type="number" value="${tot.goals_against ?? 0}" class="f-ctrl"></div>
                <div class="f-cell"><div class="f-lbl"><span>TOTAL POINTS</span></div><input id="lt-pts" type="number" value="${tot.points ?? 0}" class="f-ctrl" style="color:#34d399;"></div>
                <div class="f-cell"><div class="f-lbl"><span>HOME W / D / L</span></div><input type="text" readonly value="${hm.won ?? 0} / ${hm.drawn ?? 0} / ${hm.lost ?? 0}" class="f-ctrl"></div>
                <div class="f-cell"><div class="f-lbl"><span>AWAY W / D / L</span></div><input type="text" readonly value="${aw.won ?? 0} / ${aw.drawn ?? 0} / ${aw.lost ?? 0}" class="f-ctrl"></div>
              </div>
              <button class="btn btn-amber" style="margin-top:10px;" onclick="WS.stageGlobal('league_table_edit', {team_id:Number(document.getElementById('lt-team').value), won:Number(document.getElementById('lt-w').value), drawn:Number(document.getElementById('lt-d').value), lost:Number(document.getElementById('lt-l').value), goals_for:Number(document.getElementById('lt-gf').value), goals_against:Number(document.getElementById('lt-ga').value), points:Number(document.getElementById('lt-pts').value)});WS.toast('League table row staged');">STAGE LEAGUE STANDINGS EDIT</button>
            </div>
          </div>
        </div>
      `;
    } else if (sub === "fixtures") {
      box.innerHTML = `
        <div class="insp-header">
          <div class="insp-title-block">
            <span class="insp-name">FIXTURE & MATCH SCORE EDITOR // ${this.esc(r.home_club_name || r.home_team_id)} vs ${this.esc(r.away_club_name || r.away_team_id)}</span>
            <span class="insp-sub">Fixture Index #${idx} · Date: ${this.esc(r.date || "")} · Stage: ${r.stage_id || 0}</span>
          </div>
        </div>
        <div class="insp-body">
          <div class="panel-box">
            <div class="panel-head"><span>EDIT FIXTURE DATE, KICK-OFF TIME & FINAL SCORE (SYNCS SPAN_REGION + STAGE RESULTS + MATCH SUMMARY)</span></div>
            <div class="panel-content">
              <div class="field-grid">
                <div class="f-cell"><div class="f-lbl"><span>FIXTURE INDEX</span></div><input id="fx-idx" type="number" value="${idx}" class="f-ctrl"></div>
                <div class="f-cell"><div class="f-lbl"><span>NEW MATCH DATE</span></div><input id="fx-date" type="text" value="${this.esc(r.date || '')}" class="f-ctrl"></div>
                <div class="f-cell"><div class="f-lbl"><span>KICK-OFF TIME</span></div><input id="fx-ko" type="text" value="${this.esc(r.kick_off_time || '20:00')}" class="f-ctrl"></div>
                <div class="f-cell"><div class="f-lbl"><span>HOME GOALS</span></div><input id="fx-hg" type="number" min="0" value="${r.home_goals ?? 0}" class="f-ctrl"></div>
                <div class="f-cell"><div class="f-lbl"><span>AWAY GOALS</span></div><input id="fx-ag" type="number" min="0" value="${r.away_goals ?? 0}" class="f-ctrl"></div>
                <div class="f-cell"><div class="f-lbl"><span>MARK PLAYED</span></div><select id="fx-pl" class="f-ctrl"><option value="1" ${r.played ? 'selected' : ''}>Played (True)</option><option value="0" ${!r.played ? 'selected' : ''}>Unplayed (False)</option></select></div>
              </div>
              <button class="btn btn-amber" style="margin-top:10px;" onclick="WS.stageGlobal('fixture_edit', {fixture_index:Number(document.getElementById('fx-idx').value), new_date:document.getElementById('fx-date').value, new_kick_off_time:document.getElementById('fx-ko').value, new_home_goals:Number(document.getElementById('fx-hg').value), new_away_goals:Number(document.getElementById('fx-ag').value), new_played:document.getElementById('fx-pl').value==='1'});WS.toast('Fixture edit staged');">STAGE FIXTURE EDIT</button>
            </div>
          </div>
        </div>
      `;
    } else if (sub === "training") {
      const wks = r.weeks || [];
      const wkRows = wks.map((w, wi) => `
        <tr>
          <td class="mono">#${wi}</td>
          <td class="mono">${this.esc(w.date || w.week_date || "")}</td>
          <td class="mono">Focus Code: ${w.focus?.raw ?? w.focus ?? 0}</td>
        </tr>
      `).join("");
      box.innerHTML = `
        <div class="insp-header"><div class="insp-title-block"><span class="insp-name">TRAINING SCHEDULE & MENTORING GROUPS (TRAINING_MAN.DAT)</span></div></div>
        <div class="insp-body">
          <div class="tech-grid-2">
            <div class="panel-box">
              <div class="panel-head"><span>EDIT WEEKLY TRAINING SCHEDULE</span></div>
              <div class="panel-content">
                <div class="field-grid">
                  <div class="f-cell"><div class="f-lbl"><span>CLUB UID / TEAM ID</span></div><input id="tr-club" type="number" value="${r.club_uid || r.team_id || 0}" class="f-ctrl"></div>
                  <div class="f-cell"><div class="f-lbl"><span>WEEK INDEX</span></div><input id="tr-widx" type="number" value="0" class="f-ctrl"></div>
                  <div class="f-cell"><div class="f-lbl"><span>FOCUS CODE</span></div><input id="tr-focus" type="number" value="1" class="f-ctrl"></div>
                </div>
                <button class="btn btn-xs btn-amber" style="margin-top:8px;margin-bottom:10px;" onclick="WS.stageGlobal('training_week_edit', {team_or_club:Number(document.getElementById('tr-club').value), week_index:Number(document.getElementById('tr-widx').value), focus_code:Number(document.getElementById('tr-focus').value)});WS.toast('Training week staged');">STAGE TRAINING WEEK</button>
                <table class="data-grid"><thead><tr><th style="width:50px;">WK</th><th>DATE</th><th>FOCUS</th></tr></thead><tbody>${wkRows}</tbody></table>
              </div>
            </div>
            <div class="panel-box">
              <div class="panel-head"><span>EDIT MENTORING GROUP</span></div>
              <div class="panel-content">
                <div class="field-grid">
                  <div class="f-cell"><div class="f-lbl"><span>GROUP INDEX</span></div><input id="mn-gidx" type="number" value="0" class="f-ctrl"></div>
                  <div class="f-cell"><div class="f-lbl"><span>GROUP NAME</span></div><input id="mn-name" type="text" placeholder="Group 1" class="f-ctrl"></div>
                  <div class="f-cell"><div class="f-lbl"><span>PLAYER SLOT</span></div><input id="mn-slot" type="number" value="0" class="f-ctrl"></div>
                  <div class="f-cell"><div class="f-lbl"><span>NEW PLAYER UID</span></div><input id="mn-puid" type="number" placeholder="UID" class="f-ctrl"></div>
                </div>
                <button class="btn btn-xs btn-cyan" style="margin-top:8px;" onclick="WS.stageGlobal('mentoring_group_edit', {group_index:Number(document.getElementById('mn-gidx').value), name:document.getElementById('mn-name').value, player_slot:Number(document.getElementById('mn-slot').value), new_player:document.getElementById('mn-puid').value});WS.toast('Mentoring group staged');">STAGE MENTORING EDIT</button>
              </div>
            </div>
          </div>
        </div>
      `;
    } else if (sub === "rules") {
      box.innerHTML = `
        <div class="insp-header"><div class="insp-title-block"><span class="insp-name">TRANSFER WINDOWS & COMPETITION RULES EDITOR</span></div></div>
        <div class="insp-body">
          <div class="tech-grid-2">
            <div class="panel-box">
              <div class="panel-head"><span>TRANSFER WINDOW #${idx}</span></div>
              <div class="panel-content">
                <div class="field-grid">
                  <div class="f-cell"><div class="f-lbl"><span>WINDOW INDEX</span></div><input id="tw-idx" type="number" value="${idx}" class="f-ctrl"></div>
                  <div class="f-cell"><div class="f-lbl"><span>START DAY (1..31)</span></div><input id="tw-sd" type="number" value="${r.start_day || 1}" class="f-ctrl"></div>
                  <div class="f-cell"><div class="f-lbl"><span>START MONTH (1..12)</span></div><input id="tw-sm" type="number" value="${r.start_month || 7}" class="f-ctrl"></div>
                  <div class="f-cell"><div class="f-lbl"><span>END DAY (1..31)</span></div><input id="tw-ed" type="number" value="${r.end_day || 31}" class="f-ctrl"></div>
                  <div class="f-cell"><div class="f-lbl"><span>END MONTH (1..12)</span></div><input id="tw-em" type="number" value="${r.end_month || 8}" class="f-ctrl"></div>
                  <div class="f-cell"><div class="f-lbl"><span>WINDOW TYPE</span></div><input id="tw-tp" type="number" value="${r.window_type?.raw ?? r.window_type ?? 0}" class="f-ctrl"></div>
                </div>
                <button class="btn btn-xs btn-amber" style="margin-top:8px;" onclick="WS.stageGlobal('transfer_window_edit', {window_index:Number(document.getElementById('tw-idx').value), start_day:Number(document.getElementById('tw-sd').value), start_month:Number(document.getElementById('tw-sm').value), end_day:Number(document.getElementById('tw-ed').value), end_month:Number(document.getElementById('tw-em').value), window_type:Number(document.getElementById('tw-tp').value)});WS.toast('Transfer window staged');">STAGE TRANSFER WINDOW</button>
              </div>
            </div>
            <div class="panel-box">
              <div class="panel-head"><span>COMPETITION RULES (PROMOTION / PLAYOFF / RELEGATION PLACES)</span></div>
              <div class="panel-content">
                <div class="field-grid">
                  <div class="f-cell"><div class="f-lbl"><span>RULES BLOCK INDEX</span></div><input id="cr-idx" type="number" value="0" class="f-ctrl"></div>
                  <div class="f-cell"><div class="f-lbl"><span>PROMOTION PLACES</span></div><input id="cr-pro" type="number" value="2" class="f-ctrl"></div>
                  <div class="f-cell"><div class="f-lbl"><span>PLAYOFF PLACES</span></div><input id="cr-plo" type="number" value="4" class="f-ctrl"></div>
                  <div class="f-cell"><div class="f-lbl"><span>RELEGATION PLACES</span></div><input id="cr-rel" type="number" value="3" class="f-ctrl"></div>
                </div>
                <button class="btn btn-xs btn-cyan" style="margin-top:8px;" onclick="WS.stageGlobal('competition_rules_edit', {rules_index:Number(document.getElementById('cr-idx').value), promotion_places:Number(document.getElementById('cr-pro').value), playoff_places:Number(document.getElementById('cr-plo').value), relegation_places:Number(document.getElementById('cr-rel').value)});WS.toast('Competition rules staged');">STAGE COMPETITION RULES</button>
              </div>
            </div>
          </div>
        </div>
      `;
    }
  },


  /* =========================================================================
     MODULE 05: 28 TABLES, 81 ZSTD SECTIONS, RAW HEX PATCHER & PRE-GAME DBS
     ========================================================================= */
  async setBinaryLabMode(mode) {
    this.binaryLabMode = mode;
    document.getElementById("blab-mode-tables")?.classList.toggle("btn-amber", mode === "tables");
    document.getElementById("blab-mode-sections")?.classList.toggle("btn-amber", mode === "sections");
    document.getElementById("blab-mode-pregame")?.classList.toggle("btn-amber", mode === "pregame");

    const tSel = document.getElementById("blab-table-select");
    if (tSel) tSel.style.display = mode === "tables" ? "inline-block" : "none";

    if (mode === "tables") {
      await this.loadSelectedRawTable();
    } else if (mode === "sections") {
      await this.loadSectionsList();
    } else if (mode === "pregame") {
      await this.loadPregameAndFormulas();
    }
  },

  debounceRawTable() {
    clearTimeout(this._rawTableTimer);
    this._rawTableTimer = setTimeout(() => {
      if (this.binaryLabMode === "tables") this.loadSelectedRawTable();
      else if (this.binaryLabMode === "sections") this.renderSectionsGrid();
    }, 140);
  },

  async loadSelectedRawTable() {
    const tbl = document.getElementById("blab-table-select")?.value || "players";
    const q = (document.getElementById("blab-q")?.value || "").trim();
    const limit = document.getElementById("blab-limit")?.value || "200";
    this.setBusy(true, `READING TABLE [${tbl.toUpperCase()}]...`);
    try {
      const res = await this.apiGet(`/api/save-table?table=${encodeURIComponent(tbl)}&q=${encodeURIComponent(q)}&limit=${limit}`);
      this.rawTableRows = res.rows || [];
      const meta = document.getElementById("blab-grid-meta");
      if (meta) meta.textContent = `TABLE [${tbl}] // ${this.fmtNum(res.total)} TOTAL (${this.rawTableRows.length} SHOWN)`;

      const thead = document.getElementById("blab-thead");
      const tbody = document.getElementById("blab-tbody");
      if (thead) thead.innerHTML = `<tr><th style="width:52px;">#</th><th style="width:90px;">UID / KEY</th><th>SUMMARY</th><th style="width:120px;">TYPE / INFO</th></tr>`;
      if (tbody) {
        tbody.innerHTML = this.rawTableRows.map((r, i) => {
          const uid = r.uid ?? r.id ?? r.unique_id ?? r.club_uid ?? r.player_uid ?? i;
          const title = r.name || r.full_name || r.club_name || r.headline || r.stadium_name || r.competition_name || r.manager_name || JSON.stringify(r).slice(0, 72);
          const info = r.position || r.role || r.date || r.status || r.category || r.nation || "";
          return `<tr data-idx="${i}" onclick="WS.selectRawTableRow(${i})">
            <td class="mono">#${i}</td>
            <td class="mono" style="color:var(--sig-cyan);">${this.esc(uid)}</td>
            <td style="font-weight:600;color:var(--txt-0);">${this.esc(title)}</td>
            <td class="mono" style="color:var(--txt-2);">${this.esc(typeof info === 'object' ? (info.name || '') : info)}</td>
          </tr>`;
        }).join("");
      }
      if (this.rawTableRows.length > 0) {
        this.selectRawTableRow(0);
      } else {
        this.selectedRawRow = null;
        this.renderRawTableInspector(tbl);
      }
      this.setBusy(false, `TABLE [${tbl.toUpperCase()}] LOADED`);
    } catch (err) {
      this.setBusy(false, "TABLE LOAD ERROR");
      this.toast(err.message, true);
    }
  },

  selectRawTableRow(idx) {
    const tbl = document.getElementById("blab-table-select")?.value || "players";
    this.selectedRawRow = { index: idx, table: tbl, row: this.rawTableRows[idx] };
    document.querySelectorAll("#blab-tbody tr").forEach(tr => {
      tr.classList.toggle("selected", Number(tr.getAttribute("data-idx")) === idx);
    });
    this.renderRawTableInspector(tbl);
  },

  renderRawTableInspector(tbl) {
    const box = document.getElementById("blab-inspector");
    if (!box) return;
    const item = this.selectedRawRow;
    const r = (item && item.row) || {};
    const idx = item ? item.index : 0;

    let customEditorHtml = "";
    if (tbl === "hall_of_fame") {
      customEditorHtml = `
        <div class="panel-box">
          <div class="panel-head"><span>HALL OF FAME ENTRY EDITOR (HALL_OF_FAME.DAT)</span></div>
          <div class="panel-content">
            <div class="field-grid">
              <div class="f-cell"><div class="f-lbl"><span>ENTRY INDEX</span></div><input id="hof-idx" type="number" value="${idx}" class="f-ctrl"></div>
              <div class="f-cell"><div class="f-lbl"><span>FIRST NAME</span></div><input id="hof-fn" type="text" value="${this.esc(r.first_name || '')}" class="f-ctrl"></div>
              <div class="f-cell"><div class="f-lbl"><span>LAST NAME</span></div><input id="hof-ln" type="text" value="${this.esc(r.last_name || '')}" class="f-ctrl"></div>
              <div class="f-cell"><div class="f-lbl"><span>MAJOR TROPHIES</span></div><input id="hof-maj" type="number" value="${r.major_trophies ?? 0}" class="f-ctrl"></div>
              <div class="f-cell"><div class="f-lbl"><span>MINOR TROPHIES</span></div><input id="hof-min" type="number" value="${r.minor_trophies ?? 0}" class="f-ctrl"></div>
              <div class="f-cell"><div class="f-lbl"><span>POINTS</span></div><input id="hof-pts" type="number" value="${r.points ?? 0}" class="f-ctrl"></div>
            </div>
            <button class="btn btn-xs btn-amber" style="margin-top:8px;" onclick="WS.stageGlobal('hall_of_fame_edit', {entry_index:Number(document.getElementById('hof-idx').value), first_name:document.getElementById('hof-fn').value, last_name:document.getElementById('hof-ln').value, major_trophies:Number(document.getElementById('hof-maj').value), minor_trophies:Number(document.getElementById('hof-min').value), points:Number(document.getElementById('hof-pts').value)});WS.toast('Hall of Fame edit staged');">STAGE HALL OF FAME EDIT</button>
          </div>
        </div>
      `;
    } else if (tbl === "takeovers") {
      customEditorHtml = `
        <div class="panel-box">
          <div class="panel-head"><span>BOARD TAKEOVER EDITOR</span></div>
          <div class="panel-content">
            <div class="field-grid">
              <div class="f-cell"><div class="f-lbl"><span>TAKEOVER INDEX</span></div><input id="tk-idx" type="number" value="${idx}" class="f-ctrl"></div>
              <div class="f-cell"><div class="f-lbl"><span>CLUB UID</span></div><input id="tk-club" type="number" value="${r.club_uid || 0}" class="f-ctrl"></div>
              <div class="f-cell"><div class="f-lbl"><span>TAKEOVER TYPE</span></div><input id="tk-type" type="number" value="${r.takeover_type?.raw ?? r.takeover_type ?? 1}" class="f-ctrl"></div>
              <div class="f-cell"><div class="f-lbl"><span>STATUS CODE</span></div><input id="tk-stat" type="number" value="${r.status?.raw ?? r.status ?? 1}" class="f-ctrl"></div>
              <div class="f-cell"><div class="f-lbl"><span>START DATE</span></div><input id="tk-date" type="text" value="${this.esc(r.start_date || '2026-07-01')}" class="f-ctrl"></div>
            </div>
            <button class="btn btn-xs btn-amber" style="margin-top:8px;" onclick="WS.stageGlobal('board_takeover_edit', {takeover_index:Number(document.getElementById('tk-idx').value), club:Number(document.getElementById('tk-club').value), takeover_type:Number(document.getElementById('tk-type').value), status:Number(document.getElementById('tk-stat').value), start_date:document.getElementById('tk-date').value});WS.toast('Board takeover edit staged');">STAGE TAKEOVER EDIT</button>
          </div>
        </div>
      `;
    } else if (tbl === "shortlists") {
      customEditorHtml = `
        <div class="panel-box">
          <div class="panel-head"><span>SHORTLIST ENTRY EDITOR</span></div>
          <div class="panel-content">
            <div class="field-grid">
              <div class="f-cell"><div class="f-lbl"><span>SHORTLIST INDEX</span></div><input id="sh-idx" type="number" value="${idx}" class="f-ctrl"></div>
              <div class="f-cell"><div class="f-lbl"><span>PLAYER SLOT</span></div><input id="sh-slot" type="number" value="0" class="f-ctrl"></div>
              <div class="f-cell"><div class="f-lbl"><span>NEW PLAYER UID</span></div><input id="sh-puid" type="number" placeholder="Player UID" class="f-ctrl"></div>
            </div>
            <button class="btn btn-xs btn-amber" style="margin-top:8px;" onclick="WS.stageGlobal('shortlist_edit', {shortlist_index:Number(document.getElementById('sh-idx').value), slot_index:Number(document.getElementById('sh-slot').value), new_player:Number(document.getElementById('sh-puid').value)});WS.toast('Shortlist edit staged');">STAGE SHORTLIST EDIT</button>
          </div>
        </div>
      `;
    } else if (tbl === "offers") {
      customEditorHtml = `
        <div class="panel-box">
          <div class="panel-head"><span>CONTRACT OFFER EDITOR</span></div>
          <div class="panel-content">
            <div class="field-grid">
              <div class="f-cell"><div class="f-lbl"><span>OFFER INDEX</span></div><input id="of-idx" type="number" value="${idx}" class="f-ctrl"></div>
              <div class="f-cell"><div class="f-lbl"><span>WEEKLY WAGE (€)</span></div><input id="of-wage" type="number" value="${r.weekly_wage || 25000}" class="f-ctrl"></div>
              <div class="f-cell"><div class="f-lbl"><span>EXPIRY DATE</span></div><input id="of-exp" type="text" value="${this.esc(r.contract_expiry || '2030-06-30')}" class="f-ctrl"></div>
              <div class="f-cell"><div class="f-lbl"><span>SQUAD STATUS</span></div><input id="of-sq" type="number" value="${r.squad_status?.raw ?? 1}" class="f-ctrl"></div>
            </div>
            <button class="btn btn-xs btn-amber" style="margin-top:8px;" onclick="WS.stageGlobal('contract_offer_edit', {offer_index:Number(document.getElementById('of-idx').value), weekly_wage:Number(document.getElementById('of-wage').value), contract_expiry:document.getElementById('of-exp').value, squad_status:Number(document.getElementById('of-sq').value)});WS.toast('Contract offer staged');">STAGE OFFER EDIT</button>
          </div>
        </div>
      `;
    } else if (tbl === "agents") {
      customEditorHtml = `
        <div class="panel-box">
          <div class="panel-head"><span>AGENT CLIENT EDITOR</span></div>
          <div class="panel-content">
            <div class="field-grid">
              <div class="f-cell"><div class="f-lbl"><span>AGENT INDEX</span></div><input id="ag-idx" type="number" value="${idx}" class="f-ctrl"></div>
              <div class="f-cell"><div class="f-lbl"><span>CLIENT SLOT</span></div><input id="ag-slot" type="number" value="0" class="f-ctrl"></div>
              <div class="f-cell"><div class="f-lbl"><span>NEW PLAYER UID</span></div><input id="ag-puid" type="number" placeholder="Player UID" class="f-ctrl"></div>
            </div>
            <button class="btn btn-xs btn-amber" style="margin-top:8px;" onclick="WS.stageGlobal('agent_edit', {agent_index:Number(document.getElementById('ag-idx').value), client_slot:Number(document.getElementById('ag-slot').value), new_player:Number(document.getElementById('ag-puid').value)});WS.toast('Agent edit staged');">STAGE AGENT EDIT</button>
          </div>
        </div>
      `;
    } else if (tbl === "news") {
      customEditorHtml = `
        <div class="panel-box">
          <div class="panel-head"><span>IN-GAME NEWS HEADLINE EDITOR</span></div>
          <div class="panel-content">
            <div class="field-grid">
              <div class="f-cell"><div class="f-lbl"><span>NEWS INDEX</span></div><input id="nw-idx" type="number" value="${idx}" class="f-ctrl"></div>
              <div class="f-cell"><div class="f-lbl"><span>HEADLINE</span></div><input id="nw-hdl" type="text" value="${this.esc(r.headline || '')}" class="f-ctrl"></div>
              <div class="f-cell"><div class="f-lbl"><span>DATE</span></div><input id="nw-dt" type="text" value="${this.esc(r.date || '')}" class="f-ctrl"></div>
            </div>
            <button class="btn btn-xs btn-amber" style="margin-top:8px;" onclick="WS.stageGlobal('news_edit', {news_index:Number(document.getElementById('nw-idx').value), new_headline:document.getElementById('nw-hdl').value, new_date:document.getElementById('nw-dt').value});WS.toast('News edit staged');">STAGE NEWS EDIT</button>
          </div>
        </div>
      `;
    } else if (tbl === "job-vacancies") {
      customEditorHtml = `
        <div class="panel-box">
          <div class="panel-head"><span>JOB VACANCY EDITOR</span></div>
          <div class="panel-content">
            <div class="field-grid">
              <div class="f-cell"><div class="f-lbl"><span>CLUB UID</span></div><input id="jv-club" type="number" value="${r.club_uid || 0}" class="f-ctrl"></div>
              <div class="f-cell"><div class="f-lbl"><span>ROLE CODE</span></div><input id="jv-role" type="number" value="${r.role?.raw ?? r.role_code ?? 0}" class="f-ctrl"></div>
              <div class="f-cell"><div class="f-lbl"><span>STATUS CODE</span></div><input id="jv-stat" type="number" value="${r.status?.raw ?? r.status_code ?? 1}" class="f-ctrl"></div>
              <div class="f-cell"><div class="f-lbl"><span>DATE</span></div><input id="jv-date" type="text" value="${this.esc(r.date || '2026-07-01')}" class="f-ctrl"></div>
            </div>
            <button class="btn btn-xs btn-amber" style="margin-top:8px;" onclick="WS.stageGlobal('job_vacancy_edit', {club:Number(document.getElementById('jv-club').value), new_role:Number(document.getElementById('jv-role').value), new_status:Number(document.getElementById('jv-stat').value), new_date:document.getElementById('jv-date').value});WS.toast('Job vacancy edit staged');">STAGE JOB VACANCY EDIT</button>
          </div>
        </div>
      `;
    } else if (tbl === "injury-types") {
      customEditorHtml = `
        <div class="panel-box">
          <div class="panel-head"><span>INJURY DEFINITION EDITOR</span></div>
          <div class="panel-content">
            <div class="field-grid">
              <div class="f-cell"><div class="f-lbl"><span>INJURY ID</span></div><input id="it-id" type="number" value="${r.id || r.uid || 1}" class="f-ctrl"></div>
              <div class="f-cell"><div class="f-lbl"><span>MIN DAYS</span></div><input id="it-min" type="number" value="${r.min_days ?? 1}" class="f-ctrl"></div>
              <div class="f-cell"><div class="f-lbl"><span>MAX DAYS</span></div><input id="it-max" type="number" value="${r.max_days ?? 7}" class="f-ctrl"></div>
              <div class="f-cell"><div class="f-lbl"><span>CATEGORY</span></div><input id="it-cat" type="number" value="${r.category?.raw ?? r.category ?? 1}" class="f-ctrl"></div>
            </div>
            <button class="btn btn-xs btn-amber" style="margin-top:8px;" onclick="WS.stageGlobal('injury_type_edit', {injury:Number(document.getElementById('it-id').value), min_days:Number(document.getElementById('it-min').value), max_days:Number(document.getElementById('it-max').value), category:Number(document.getElementById('it-cat').value)});WS.toast('Injury type edit staged');">STAGE INJURY TYPE EDIT</button>
          </div>
        </div>
      `;
    } else if (tbl === "name-pools") {
      customEditorHtml = `
        <div class="panel-box">
          <div class="panel-head"><span>NAME POOL ENTRY EDITOR (FIRST / COMMON / LAST NAMES)</span></div>
          <div class="panel-content">
            <div class="field-grid">
              <div class="f-cell"><div class="f-lbl"><span>POOL</span></div><select id="np-pool" class="f-ctrl"><option value="first">first</option><option value="common">common</option><option value="last">last</option></select></div>
              <div class="f-cell"><div class="f-lbl"><span>NAME ID / OLD TEXT</span></div><input id="np-id" type="text" value="${this.esc(r.id || r.name || '')}" class="f-ctrl"></div>
              <div class="f-cell"><div class="f-lbl"><span>NEW NAME</span></div><input id="np-new" type="text" value="${this.esc(r.name || '')}" class="f-ctrl"></div>
              <div class="f-cell"><div class="f-lbl"><span>NATION ID</span></div><input id="np-nat" type="number" value="${r.nation_id || 0}" class="f-ctrl"></div>
            </div>
            <button class="btn btn-xs btn-amber" style="margin-top:8px;" onclick="WS.stageGlobal('name_pool_edit', {pool:document.getElementById('np-pool').value, name_id_or_text:document.getElementById('np-id').value, new_name:document.getElementById('np-new').value, new_nation:Number(document.getElementById('np-nat').value)});WS.toast('Name pool edit staged');">STAGE NAME POOL EDIT</button>
          </div>
        </div>
      `;
    }

    const globalMetaCard = `
      <div class="panel-box">
        <div class="panel-head"><span>SAVE METADATA, HUMAN MANAGER & FOG-OF-WAR UNLOCKER</span></div>
        <div class="panel-content">
          <div class="field-grid">
            <div class="f-cell"><div class="f-lbl"><span>SAVE GAME NAME</span></div><input id="gm-savename" type="text" placeholder="New save title" class="f-ctrl" onchange="WS.stageGlobal('save_name', this.value)"></div>
            <div class="f-cell"><div class="f-lbl"><span>HUMAN MANAGER FIRST NAME</span></div><input id="gm-hmfn" type="text" placeholder="First name" class="f-ctrl"></div>
            <div class="f-cell"><div class="f-lbl"><span>HUMAN MANAGER LAST NAME</span></div><input id="gm-hmln" type="text" placeholder="Last name" class="f-ctrl"></div>
            <div class="f-cell"><div class="f-lbl"><span>HUMAN MANAGER CLUB UID</span></div><input id="gm-hmclub" type="number" placeholder="Club UID" class="f-ctrl"></div>
          </div>
          <div style="display:flex;gap:6px;margin-top:8px;">
            <button class="btn btn-xs btn-cyan" onclick="WS.stageGlobal('human_manager_edit', {first_name:document.getElementById('gm-hmfn').value||undefined, last_name:document.getElementById('gm-hmln').value||undefined, club:document.getElementById('gm-hmclub').value?Number(document.getElementById('gm-hmclub').value):undefined});WS.toast('Human manager edit staged');">STAGE HUMAN MANAGER</button>
            <button class="btn btn-xs btn-emerald" onclick="WS.stageGlobal('unlock_hidden_attributes', true);WS.toast('Fog-of-War Attribute Mask Unlocker staged');">UNLOCK FOG-OF-WAR ATTRIBUTE MASK</button>
          </div>
        </div>
      </div>
    `;

    box.innerHTML = `
      <div class="insp-header">
        <div class="insp-title-block">
          <div class="insp-title-row">
            <span class="insp-name">TABLE RECORD INSPECTOR // [${this.esc(tbl)}] #${idx}</span>
          </div>
          <div class="insp-sub">Structured deserialized record + direct binary mutation controls</div>
        </div>
      </div>
      <div class="insp-body">
        ${customEditorHtml}
        ${globalMetaCard}
        <div class="panel-box">
          <div class="panel-head"><span>DESERIALIZED RECORD PAYLOAD (JSON)</span></div>
          <div class="panel-content">
            <pre class="mono" style="margin:0;font-size:11px;color:var(--txt-1);white-space:pre-wrap;word-break:break-all;max-height:420px;overflow:auto;">${this.esc(JSON.stringify(r, null, 2))}</pre>
          </div>
        </div>
      </div>
    `;
  },

  async loadSectionsList() {
    this.setBusy(true, "SCANNING 81+ ZSTD CONTAINER SECTIONS...");
    try {
      const res = await this.apiGet("/api/save-sections");
      this.sectionsList = res.sections || [];
      this.renderSectionsGrid();
      if (this.sectionsList.length > 0) {
        await this.selectSectionRow(this.sectionsList[0].name);
      }
      this.setBusy(false, `${this.sectionsList.length} ZSTD SECTIONS INDEXED`);
    } catch (err) {
      this.setBusy(false, "SECTIONS SCAN FAILED");
      this.toast(err.message, true);
    }
  },

  renderSectionsGrid() {
    const q = (document.getElementById("blab-q")?.value || "").trim().toLowerCase();
    const filtered = this.sectionsList.filter(s => !q || String(s.name).toLowerCase().includes(q) || String(s.description || "").toLowerCase().includes(q));
    const meta = document.getElementById("blab-grid-meta");
    if (meta) meta.textContent = `ZSTD CONTAINER // ${filtered.length} / ${this.sectionsList.length} SECTIONS`;

    const thead = document.getElementById("blab-thead");
    const tbody = document.getElementById("blab-tbody");
    if (thead) thead.innerHTML = `<tr><th>SECTION NAME</th><th style="width:95px;">COMP (KB)</th><th style="width:105px;">DECOMP (KB)</th><th style="width:65px;">RATIO</th></tr>`;
    if (tbody) {
      tbody.innerHTML = filtered.map(s => {
        const compKb = ((s.compressed_size || 0) / 1024).toFixed(1);
        const decKb = ((s.decompressed_size || 0) / 1024).toFixed(1);
        const sel = (this.selectedSectionDetail && this.selectedSectionDetail.name === s.name) ? "selected" : "";
        return `<tr class="${sel}" data-sec="${this.esc(s.name)}" onclick="WS.selectSectionRow('${this.esc(s.name)}')">
          <td><span class="mono" style="font-weight:700;color:var(--txt-0);">${this.esc(s.name)}</span><div style="font-size:10px;color:var(--txt-2);">${this.esc(s.description || "")}</div></td>
          <td class="mono">${compKb}</td>
          <td class="mono" style="color:var(--sig-cyan);">${decKb}</td>
          <td class="mono">${s.ratio || 0}x</td>
        </tr>`;
      }).join("");
    }
  },

  async selectSectionRow(name) {
    document.querySelectorAll("#blab-tbody tr").forEach(tr => {
      tr.classList.toggle("selected", tr.getAttribute("data-sec") === name);
    });
    const detail = await this.apiGet(`/api/section-detail?name=${encodeURIComponent(name)}`);
    this.selectedSectionDetail = detail;
    this.renderSectionInspector();
  },

  renderSectionInspector() {
    const box = document.getElementById("blab-inspector");
    if (!box || !this.selectedSectionDetail) return;
    const d = this.selectedSectionDetail;
    const strs = (d.sample_strings || []).slice(0, 40).map(s => `<span class="badge mono">${this.esc(s)}</span>`).join(" ");
    const ints = (d.int32_preview || []).join(", ");

    box.innerHTML = `
      <div class="insp-header">
        <div class="insp-title-block">
          <div class="insp-title-row">
            <span class="insp-name mono">${this.esc(d.name)}</span>
            <span class="badge badge-cyan mono">DECOMPRESSED: ${this.fmtNum(d.size || 0)} BYTES</span>
          </div>
          <div class="insp-sub">${this.esc(d.description || "TAD Zstd Binary Section")} · Non-Zero Ratio: ${((d.non_zero_ratio || 0) * 100).toFixed(1)}%</div>
        </div>
      </div>
      <div class="insp-body">
        <div class="panel-box">
          <div class="panel-head"><span>RAW SECTION BINARY HEX PATCHER (IN-PLACE ZSTD RECOMPRESSION)</span><span>CAUTION: DIRECT BYTE WRITE</span></div>
          <div class="panel-content">
            <div class="field-grid">
              <div class="f-cell"><div class="f-lbl"><span>SECTION NAME</span></div><input id="rsp-sec" type="text" value="${this.esc(d.name)}" class="f-ctrl"></div>
              <div class="f-cell"><div class="f-lbl"><span>BYTE OFFSET (DECIMAL)</span></div><input id="rsp-off" type="number" min="0" value="0" class="f-ctrl"></div>
              <div class="f-cell" style="grid-column:span 2;"><div class="f-lbl"><span>HEX BYTES TO WRITE (E.G. 90 90 OR 01 00 00 00)</span></div><input id="rsp-hex" type="text" placeholder="01 00 00 00" class="f-ctrl"></div>
            </div>
            <button class="btn btn-xs btn-amber" style="margin-top:8px;" onclick="WS.stageGlobal('raw_section_patch', {section_name:document.getElementById('rsp-sec').value, offset:Number(document.getElementById('rsp-off').value), hex_bytes:document.getElementById('rsp-hex').value});WS.toast('Raw binary hex patch staged');">STAGE RAW SECTION HEX PATCH</button>
          </div>
        </div>

        <div class="panel-box">
          <div class="panel-head"><span>FIRST 64 BYTES HEADER (HEX) & INT32 PREVIEW</span></div>
          <div class="panel-content">
            <div class="f-lbl"><span>64-BYTE HEADER HEX</span></div>
            <div class="mono" style="padding:8px;background:var(--bg-0);border:1px solid var(--line-0);color:var(--sig-amber);font-size:11px;word-break:break-all;margin-bottom:8px;">${this.esc(d.header_hex || "")}</div>
            <div class="f-lbl"><span>FIRST 16 INT32 VALUES (LITTLE-ENDIAN)</span></div>
            <div class="mono" style="padding:6px;background:var(--bg-0);border:1px solid var(--line-0);color:var(--sig-cyan);font-size:11px;">[${this.esc(ints)}]</div>
          </div>
        </div>

        <div class="panel-box">
          <div class="panel-head"><span>EXTRACTED ASCII STRINGS SAMPLE</span></div>
          <div class="panel-content" style="display:flex;flex-wrap:wrap;gap:4px;">${strs || '<span style="color:var(--txt-2);">No ASCII strings in sample window</span>'}</div>
        </div>
      </div>
    `;
  },

  async loadPregameAndFormulas() {
    this.setBusy(true, "SCANNING PRE-GAME MASTER .DAT & .FMF ENGINE FORMULAS...");
    try {
      const [pg, fm] = await Promise.all([
        this.apiGet("/api/pregame-db"),
        this.apiGet("/api/formulas-reference")
      ]);
      this.pregameData = pg;
      this.formulasRef = fm;
      this.renderPregameAndFormulas();
      this.setBusy(false, "PRE-GAME .DAT & ENGINE FORMULAS LOADED");
    } catch (err) {
      this.setBusy(false, "PRE-GAME SCAN ERROR");
      this.toast(err.message, true);
    }
  },

  renderPregameAndFormulas() {
    const thead = document.getElementById("blab-thead");
    const tbody = document.getElementById("blab-tbody");
    const pg = this.pregameData || {};
    const fm = this.formulasRef || {};
    const masterTables = (pg.master_db && pg.master_db.tables) || pg.dat_files || pg.files || [];

    if (thead) thead.innerHTML = `<tr><th>MASTER DB TABLE / ARCHIVE</th><th style="width:95px;">RECORDS</th><th style="width:110px;">SIZE (KB)</th></tr>`;
    if (tbody) {
      tbody.innerHTML = masterTables.map((f, idx) => `
        <tr data-idx="${idx}">
          <td class="mono" style="color:var(--txt-0);font-weight:600;">${this.esc(f.name || f.table_name || f.file || "")}</td>
          <td class="mono" style="color:var(--sig-amber);">${this.fmtNum(f.record_count || f.count || 0)}</td>
          <td class="mono" style="color:var(--sig-cyan);">${(((f.size_bytes || f.decompressed_size || f.size || 0)) / 1024).toFixed(1)} KB</td>
        </tr>
      `).join("");
    }

    const box = document.getElementById("blab-inspector");
    if (!box) return;
    const posW = fm.ca_position_weights_10 || {};
    const posWHtml = Object.entries(posW).map(([grp, weights]) => {
      const pairs = Object.entries(weights).map(([k, w]) => `<span class="badge mono">${this.esc(k)}: <strong style="color:var(--sig-amber);">${w}</strong></span>`).join(" ");
      return `<div style="margin-bottom:8px;"><div class="mono" style="font-size:11px;font-weight:700;color:var(--sig-cyan);margin-bottom:4px;">POSITION GROUP: ${this.esc(grp)}</div><div style="display:flex;flex-wrap:wrap;gap:4px;">${pairs}</div></div>`;
    }).join("");

    box.innerHTML = `
      <div class="insp-header">
        <div class="insp-title-block">
          <div class="insp-title-row">
            <span class="insp-name">PRE-GAME MASTER .DAT EVOLUTION & DECOMPILED ENGINE FORMULAS</span>
          </div>
          <div class="insp-sub">Official position CA weights (1..10), Zero-CA Cost attributes, and Pre-Game master database telemetry</div>
        </div>
      </div>
      <div class="insp-body">
        <div class="panel-box">
          <div class="panel-head"><span>ZERO-CA COST ATTRIBUTES (DO NOT CONSUME RCA BUDGET)</span></div>
          <div class="panel-content" style="display:flex;flex-wrap:wrap;gap:6px;">
            ${(fm.zero_ca_cost_extended || []).map(k => `<span class="badge badge-emerald mono">${this.esc(this.termAttr(k))} (${this.esc(k)})</span>`).join("")}
          </div>
        </div>
        <div class="panel-box">
          <div class="panel-head"><span>OFFICIAL POSITION CA WEIGHTS (1..10 SCALE PER POSITION GROUP)</span></div>
          <div class="panel-content">${posWHtml}</div>
        </div>
        <div class="panel-box">
          <div class="panel-head"><span>PRE-GAME .DAT MASTER TELEMETRY</span></div>
          <div class="panel-content">
            <pre class="mono" style="margin:0;font-size:11px;color:var(--txt-1);white-space:pre-wrap;max-height:320px;overflow:auto;">${this.esc(JSON.stringify(pg, null, 2))}</pre>
          </div>
        </div>
      </div>
    `;
  },

  /* =========================================================================
     MODULE 06: GAME OPTIMIZER (BOOT.CONFIG, URP, VIDEOS & .EDT/.LNC/.DBC)
     ========================================================================= */
  async loadOptimizerWorkspace() {
    this.setBusy(true, "SCANNING BOOT.CONFIG, URP PROFILES, INTRO VIDEOS & RULES...");
    try {
      const [opt, rules] = await Promise.all([
        this.apiGet("/api/optimization"),
        this.apiGet("/api/rules")
      ]);
      this.optData = opt;
      this.rulesData = rules;
      this.renderOptimizerWorkspace();
      this.setBusy(false, "OPTIMIZER & RULES WORKSPACE READY");
    } catch (err) {
      this.setBusy(false, "OPTIMIZER LOAD ERROR");
      this.toast(err.message, true);
    }
  },

  renderOptimizerWorkspace() {
    const box = document.getElementById("optimizer-workspace");
    if (!box || !this.optData) return;
    const opt = this.optData;
    const bc = opt.boot_config || {};
    const curSettings = bc.values || bc.current_settings || {};
    const knownSchema = bc.known_keys_schema || {};
    const introVid = opt.intro_videos || {};
    const disk = opt.disk_footprint || {};
    const urpList = opt.urp_profiles || [];
    const dbVers = (opt.db_versions || []).map(v => v.version);
    const rules = this.rulesData || {};
    const sdObj = rules.sugar_daddy || {};
    const sdList = Array.isArray(sdObj) ? sdObj : (sdObj.entries || []);
    const rFiles = rules.files || [];
    const activeVer = rules.active_version || rules.db_version || "2700";
    const versions = dbVers.length > 0 ? dbVers : ["2600", "2630", "2700"];

    const presetList = [
      { key: "max_fps_multicore", tr: "Maksimum FPS & Çoklu Çekirdek", en: "Max FPS & Multi-Core", desc: `Native GFX Jobs=1, GC=2ms, Workers=${bc.recommended_job_workers || 6}` },
      { key: "low_latency_max_fps", tr: "Ultra Düşük Gecikme (1ms GC)", en: "Ultra Low Latency (1ms GC)", desc: "GC Slice=1ms, Native GFX Jobs=1, Debug=0" },
      { key: "fast_simulation_multicore", tr: "Hızlı Haftalık Simülasyon", en: "Fast Weekly Simulation", desc: "GC Slice=4ms, Max Worker Burst" },
      { key: "low_vram_laptop", tr: "Düşük VRAM / Laptop Dengeli", en: "Low VRAM / Laptop Safe", desc: "Native GFX Jobs=0, Bundle Cleanup=1" }
    ];

    const presetCards = presetList.map(p => `
      <div class="panel-box" style="border-color:var(--line-1);">
        <div class="panel-head"><span style="color:var(--sig-amber);">${this.esc(this.uiLang === 'tr' ? p.tr : p.en)}</span><span class="mono">${this.esc(p.key)}</span></div>
        <div class="panel-content">
          <div class="mono" style="font-size:10.5px;color:var(--txt-1);margin-bottom:8px;">${this.esc(p.desc)}</div>
          <button class="btn btn-xs btn-amber" onclick="WS.applyBootPresetUi('${this.esc(p.key)}')">APPLY PRESET</button>
        </div>
      </div>
    `).join("");

    const allKeys = Array.from(new Set([...Object.keys(knownSchema), ...Object.keys(curSettings)]));
    const keyRows = allKeys.map(k => {
      const doc = knownSchema[k] || {};
      const val = curSettings[k] !== undefined ? curSettings[k] : "";
      const desc = this.uiLang === "tr" ? (doc.desc_tr || "Özel motor parametresi") : (doc.desc_en || "Custom engine parameter");
      return `<tr>
        <td class="mono" style="color:var(--sig-cyan);font-weight:600;">${this.esc(k)}</td>
        <td><input type="text" data-boot-key="${this.esc(k)}" value="${this.esc(val)}" class="f-ctrl" style="height:24px;"></td>
        <td class="mono" style="color:var(--txt-2);">${this.esc(doc.default || "—")}</td>
        <td style="font-size:11px;color:var(--txt-1);">${this.esc(desc)}</td>
      </tr>`;
    }).join("");

    const sdRows = sdList.map((sd) => `
      <tr class="sd-row">
        <td><input type="text" class="f-ctrl sd-club" value="${this.esc(sd.club || sd.club_name || '')}"></td>
        <td>
          <select class="f-ctrl sd-type">
            <option value="FRONT_END" ${sd.type === 'FRONT_END' ? 'selected' : ''}>FRONT_END</option>
            <option value="BACK_END" ${sd.type === 'BACK_END' ? 'selected' : ''}>BACK_END</option>
            <option value="UNDERWRITER" ${sd.type === 'UNDERWRITER' ? 'selected' : ''}>UNDERWRITER</option>
          </select>
        </td>
        <td style="text-align:center;"><input type="checkbox" class="sd-en" ${sd.enabled !== false ? 'checked' : ''}></td>
        <td style="text-align:center;"><input type="checkbox" class="sd-inc" ${sd.alter_starting_finances || sd.start_flag ? 'checked' : ''}></td>
        <td><button class="btn btn-xs btn-crimson" onclick="this.closest('tr').remove()">DEL</button></td>
      </tr>
    `).join("");

    const ruleFileRows = rFiles.map(rf => `
      <tr>
        <td>
          <div class="mono" style="font-weight:600;color:var(--txt-0);">${this.esc(rf.name)}</div>
          <div style="font-size:10px;color:var(--txt-2);">${this.esc(this.uiLang === 'tr' ? rf.desc_tr : rf.desc_en)}</div>
        </td>
        <td class="mono"><span class="badge ${rf.enabled ? 'badge-emerald' : 'badge-crimson'}">${rf.enabled ? 'ACTIVE' : 'DISABLED'}</span></td>
        <td class="mono">${rf.size_kb ?? ((rf.size_bytes || 0) / 1024).toFixed(1)} KB</td>
        <td style="text-align:right;display:flex;gap:4px;justify-content:flex-end;">
          ${rf.editable_text ? `<button class="btn btn-xs" onclick="WS.openRuleTextFileUi('${this.esc(activeVer)}', '${this.esc(rf.rel_path)}')">EDIT TEXT</button>` : ""}
          <button class="btn btn-xs ${rf.enabled ? 'btn-crimson' : 'btn-emerald'}" onclick="WS.toggleRuleFileUi('${this.esc(activeVer)}', '${this.esc(rf.rel_path)}', ${rf.enabled})">${rf.enabled ? 'DISABLE' : 'ENABLE'}</button>
        </td>
      </tr>
    `).join("");

    const urpRows = urpList.map(u => `
      <tr>
        <td class="mono" style="color:var(--sig-amber);font-weight:600;">${this.esc(u.profile)}</td>
        <td class="mono">${this.esc(u.msaa)}</td>
        <td class="mono">${u.render_scale}x (${this.esc(u.upscaling_filter)})</td>
        <td class="mono">${this.esc(u.shadow_distance)}</td>
      </tr>
    `).join("");

    box.innerHTML = `
      <div class="tech-grid-4" style="margin-bottom:10px;">
        ${presetCards}
      </div>

      <div class="tech-grid-2">
        <div style="display:flex;flex-direction:column;gap:10px;">
          <div class="panel-box">
            <div class="panel-head">
              <span>FM_DATA/BOOT.CONFIG GRANULAR ENGINE PARAMETERS (${allKeys.length} KEYS // CPU CORES: ${bc.cpu_logical_cores || 8})</span>
              <div style="display:flex;gap:4px;">
                <button class="btn btn-xs btn-emerald" onclick="WS.saveBootConfigUi()">SAVE ALL KEYS TO BOOT.CONFIG</button>
                <button class="btn btn-xs" onclick="WS.restoreBootConfigUi()">RESTORE .BAK</button>
              </div>
            </div>
            <div class="panel-content">
              <div style="display:flex;gap:6px;margin-bottom:8px;">
                <input id="new-boot-key" type="text" placeholder="Custom key (e.g. gc-max-time-slice)" class="f-ctrl" style="width:240px;">
                <input id="new-boot-val" type="text" placeholder="Value" class="f-ctrl" style="width:120px;">
                <button class="btn btn-xs btn-cyan" onclick="WS.addCustomBootKeyUi()">+ ADD CUSTOM KEY</button>
              </div>
              <table class="data-grid">
                <thead><tr><th style="width:210px;">PARAMETER KEY</th><th style="width:120px;">VALUE (MANUAL)</th><th style="width:75px;">DEFAULT</th><th>ENGINE EFFECT</th></tr></thead>
                <tbody id="boot-keys-tbody">${keyRows}</tbody>
              </table>
            </div>
          </div>

          <div class="panel-box">
            <div class="panel-head">
              <span>BOOT.CONFIG RAW FILE EDITOR</span>
              <button class="btn btn-xs btn-amber" onclick="WS.saveBootRawTextUi()">SAVE RAW TEXT</button>
            </div>
            <div class="panel-content">
              <textarea id="boot-raw-textarea" class="f-ctrl" style="height:125px;font-family:var(--font-mono);">${this.esc(bc.raw_text || "")}</textarea>
            </div>
          </div>

          <div class="panel-box">
            <div class="panel-head"><span>UNITY URP RENDERING QUALITY PROFILES</span></div>
            <div class="panel-content">
              <table class="data-grid">
                <thead><tr><th>PROFILE</th><th style="width:85px;">MSAA</th><th>SCALE / UPSCALER</th><th>SHADOWS</th></tr></thead>
                <tbody>${urpRows}</tbody>
              </table>
            </div>
          </div>
        </div>

        <div style="display:flex;flex-direction:column;gap:10px;">
          <div class="panel-box">
            <div class="panel-head">
              <span>INTRO & LICENSE VIDEOS (.BUNDLE) & DISK FOOTPRINT</span>
              <div style="display:flex;gap:4px;">
                <button class="btn btn-xs btn-amber" onclick="WS.toggleVideosUi(true)">BYPASS ALL INTRO VIDEOS</button>
                <button class="btn btn-xs btn-emerald" onclick="WS.toggleVideosUi(false)">RESTORE VIDEOS</button>
              </div>
            </div>
            <div class="panel-content">
              <div class="field-grid">
                <div class="f-cell"><div class="f-lbl"><span>ACTIVE VIDEO BUNDLES</span></div><div class="mono" style="font-size:14px;font-weight:700;color:var(--sig-amber);">${introVid.active_count ?? 0}</div></div>
                <div class="f-cell"><div class="f-lbl"><span>BYPASSED (.DISABLED)</span></div><div class="mono" style="font-size:14px;font-weight:700;color:var(--sig-emerald);">${introVid.disabled_count ?? 0}</div></div>
                <div class="f-cell"><div class="f-lbl"><span>TOTAL INSTALL SIZE</span></div><div class="mono" style="font-size:14px;font-weight:700;color:var(--sig-cyan);">${disk.total_gb ?? "—"} GB</div></div>
              </div>
            </div>
          </div>

          <div class="panel-box">
            <div class="panel-head">
              <span>SUGARDADDY.EDT VISUAL EDITOR (DB ${this.esc(activeVer)})</span>
              <div style="display:flex;gap:4px;">
                <select id="rules-ver-select" class="ctrl-select" style="height:22px;" onchange="WS.loadRulesVersion(this.value)">
                  ${versions.map(v => `<option value="${this.esc(v)}" ${v === activeVer ? 'selected' : ''}>DB ${this.esc(v)}</option>`).join("")}
                </select>
                <button class="btn btn-xs btn-cyan" onclick="WS.addSugarDaddyRowUi()">+ ADD CLUB</button>
                <button class="btn btn-xs btn-emerald" onclick="WS.saveSugarDaddyUi()">SAVE SUGARDADDY.EDT</button>
              </div>
            </div>
            <div class="panel-content" style="max-height:240px;overflow:auto;">
              <table class="data-grid">
                <thead><tr><th>CLUB NAME (EXACT)</th><th style="width:130px;">TYPE</th><th style="width:65px;">ACTIVE</th><th style="width:75px;">BOOST FIN</th><th style="width:50px;"></th></tr></thead>
                <tbody id="sd-tbody">${sdRows}</tbody>
              </table>
            </div>
          </div>

          <div class="panel-box">
            <div class="panel-head"><span>.EDT / .LNC / .DBC RULE & LICENSING FILES (${rFiles.length} FILES)</span></div>
            <div class="panel-content" style="max-height:340px;overflow:auto;">
              <table class="data-grid">
                <thead><tr><th>FILE & DESCRIPTION</th><th style="width:95px;">STATUS</th><th style="width:70px;">SIZE</th><th style="width:150px;text-align:right;">ACTIONS</th></tr></thead>
                <tbody>${ruleFileRows}</tbody>
              </table>
              <div id="rule-text-editor-box" style="display:none;margin-top:10px;">
                <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:4px;">
                  <span id="rule-text-editor-title" class="mono" style="font-weight:700;color:var(--sig-amber);"></span>
                  <button class="btn btn-xs btn-emerald" onclick="WS.saveRuleTextFileUi()">SAVE RULE FILE</button>
                </div>
                <textarea id="rule-text-editor-area" class="f-ctrl" style="height:160px;font-family:var(--font-mono);"></textarea>
              </div>
            </div>
          </div>
        </div>
      </div>
    `;
  },

  async applyBootPresetUi(presetKey) {
    this.setBusy(true, `APPLYING BOOT.CONFIG PRESET [${presetKey}]...`);
    try {
      await this.apiPost("/api/optimization/boot-preset", { preset: presetKey });
      this.toast(`Preset [${presetKey}] written to boot.config`);
      await this.loadOptimizerWorkspace();
    } catch (err) {
      this.setBusy(false, "PRESET FAILED");
      this.toast(err.message, true);
    }
  },

  addCustomBootKeyUi() {
    const k = (document.getElementById("new-boot-key")?.value || "").trim();
    const v = (document.getElementById("new-boot-val")?.value || "").trim();
    if (!k) return;
    const tbody = document.getElementById("boot-keys-tbody");
    if (tbody) {
      tbody.insertAdjacentHTML("afterbegin", `
        <tr>
          <td class="mono" style="color:var(--sig-amber);font-weight:700;">${this.esc(k)}</td>
          <td><input type="text" data-boot-key="${this.esc(k)}" value="${this.esc(v)}" class="f-ctrl" style="height:24px;"></td>
          <td class="mono">custom</td>
          <td style="font-size:11px;color:var(--txt-1);">User-defined boot.config parameter</td>
        </tr>
      `);
    }
  },

  async saveBootConfigUi() {
    const values = {};
    document.querySelectorAll("[data-boot-key]").forEach(inp => {
      const k = inp.getAttribute("data-boot-key");
      const v = inp.value.trim();
      if (k) values[k] = v;
    });
    this.setBusy(true, "WRITING GRANULAR SETTINGS TO BOOT.CONFIG...");
    try {
      await this.apiPost("/api/optimization/boot-config", { values });
      this.toast("boot.config updated with granular parameters");
      await this.loadOptimizerWorkspace();
    } catch (err) {
      this.setBusy(false, "BOOT.CONFIG SAVE FAILED");
      this.toast(err.message, true);
    }
  },

  async saveBootRawTextUi() {
    const rawText = document.getElementById("boot-raw-textarea")?.value || "";
    this.setBusy(true, "SAVING RAW BOOT.CONFIG...");
    try {
      await this.apiPost("/api/optimization/boot-config", { raw_text: rawText });
      this.toast("Raw boot.config saved");
      await this.loadOptimizerWorkspace();
    } catch (err) {
      this.setBusy(false, "BOOT.CONFIG RAW SAVE FAILED");
      this.toast(err.message, true);
    }
  },

  async restoreBootConfigUi() {
    this.setBusy(true, "RESTORING BOOT.CONFIG FROM .BAK...");
    try {
      await this.apiPost("/api/optimization/boot-restore", {});
      this.toast("boot.config restored from backup");
      await this.loadOptimizerWorkspace();
    } catch (err) {
      this.setBusy(false, "RESTORE FAILED");
      this.toast(err.message, true);
    }
  },

  async toggleVideosUi(disable) {
    this.setBusy(true, disable ? "BYPASSING INTRO VIDEOS..." : "RESTORING INTRO VIDEOS...");
    try {
      await this.apiPost("/api/optimization/videos-toggle", { disable });
      this.toast(disable ? "Intro videos bypassed (.disabled)" : "Intro videos restored");
      await this.loadOptimizerWorkspace();
    } catch (err) {
      this.setBusy(false, "VIDEO TOGGLE FAILED");
      this.toast(err.message, true);
    }
  },

  async loadRulesVersion(ver) {
    this.rulesData = await this.apiGet(`/api/rules?db_version=${encodeURIComponent(ver)}`);
    this.renderOptimizerWorkspace();
  },

  addSugarDaddyRowUi() {
    const tbody = document.getElementById("sd-tbody");
    if (!tbody) return;
    tbody.insertAdjacentHTML("afterbegin", `
      <tr class="sd-row">
        <td><input type="text" class="f-ctrl sd-club" value="Galatasaray"></td>
        <td><select class="f-ctrl sd-type"><option value="FRONT_END" selected>FRONT_END</option><option value="BACK_END">BACK_END</option><option value="UNDERWRITER">UNDERWRITER</option></select></td>
        <td style="text-align:center;"><input type="checkbox" class="sd-en" checked></td>
        <td style="text-align:center;"><input type="checkbox" class="sd-inc" checked></td>
        <td><button class="btn btn-xs btn-crimson" onclick="this.closest('tr').remove()">DEL</button></td>
      </tr>
    `);
  },

  async saveSugarDaddyUi() {
    const ver = document.getElementById("rules-ver-select")?.value || "2700";
    const entries = [];
    document.querySelectorAll("#sd-tbody .sd-row").forEach(tr => {
      const club = tr.querySelector(".sd-club")?.value.trim();
      const type = tr.querySelector(".sd-type")?.value || "FRONT_END";
      const enabled = Boolean(tr.querySelector(".sd-en")?.checked);
      const alter_starting_finances = Boolean(tr.querySelector(".sd-inc")?.checked);
      if (club) entries.push({ club, type, enabled, alter_starting_finances, start_flag: alter_starting_finances ? 1 : 0 });
    });
    await this.apiPost("/api/rules/sugardaddy", { db_version: ver, entries });
    this.toast(`Saved ${entries.length} Sugar Daddy entries (${ver})`);
    await this.loadRulesVersion(ver);
  },

  async openRuleTextFileUi(version, relPath) {
    const res = await this.apiGet(`/api/rules/text-file?db_version=${encodeURIComponent(version)}&rel_path=${encodeURIComponent(relPath)}`);
    this.activeRuleFile = { version, rel_path: relPath };
    const box = document.getElementById("rule-text-editor-box");
    const title = document.getElementById("rule-text-editor-title");
    const area = document.getElementById("rule-text-editor-area");
    if (box) box.style.display = "block";
    if (title) title.textContent = `EDITING: ${version} // ${relPath}`;
    if (area) area.value = res.content || "";
  },

  async saveRuleTextFileUi() {
    if (!this.activeRuleFile) return;
    const content = document.getElementById("rule-text-editor-area")?.value || "";
    await this.apiPost("/api/rules/text-file", {
      db_version: this.activeRuleFile.version,
      rel_path: this.activeRuleFile.rel_path,
      content
    });
    this.toast(`Saved ${this.activeRuleFile.rel_path}`);
  },

  async toggleRuleFileUi(version, relPath, disable) {
    await this.apiPost("/api/rules/toggle-file", { db_version: version, rel_path: relPath, disable });
    this.toast(`${relPath} -> ${disable ? 'DISABLED' : 'ENABLED'}`);
    await this.loadRulesVersion(version);
  },

  /* =========================================================================
     MODULE 07: BINARY & UI PATCHER (DLL LIMITS + 252 STREAMED TABLES)
     ========================================================================= */
  async loadPatchesWorkspace() {
    this.setBusy(true, "SCANNING GAME_PLUGIN.DLL & 252 UNITY STREAMEDTABLES...");
    try {
      const [pRes, stRes] = await Promise.all([
        this.apiGet("/api/patches"),
        this.apiGet(`/api/patches/streamed-tables?only_unsortable=${this.onlyUnsortableTables ? 1 : 0}`)
      ]);
      this.patchesList = pRes.patches || [];
      this.streamedTables = stRes.tables || [];
      this.renderPatchesWorkspace();
      this.setBusy(false, "BINARY & BUNDLE PATCHER READY");
    } catch (err) {
      this.setBusy(false, "PATCHER SCAN ERROR");
      this.toast(err.message, true);
    }
  },

  renderPatchesWorkspace() {
    const box = document.getElementById("patches-workspace");
    if (!box) return;

    const dllPatches = this.patchesList.filter(p => p.kind === "dll_imm32" || p.kind === "dll_squad_planner" || p.key === "scout-player-limit" || p.key === "squad-planner-limit");
    const sortPatches = this.patchesList.filter(p => p.kind !== "dll_imm32" && p.kind !== "dll_squad_planner" && p.key !== "scout-player-limit" && p.key !== "squad-planner-limit");

    const dllCards = dllPatches.map(p => {
      const curLim = p.current_value ?? p.default_value ?? 50;
      const isPatched = Boolean(p.is_patched);
      const vaInfo = p.key === "scout-player-limit"
        ? `VA = ${p.va_hex || '0x180fdebd7'} (raw ${p.offset_hex || '0xfdddd7'}) // cmp r15d, imm32 (41 81 FF)`
        : `VA = ${p.va_hex || '0x180fc64ea'} (raw ${p.offset_hex || '0xfc58ea'}) // cmp ebx, imm32 (81 FB)`;
      return `
        <div class="panel-box" style="border-color:${isPatched ? 'var(--sig-emerald)' : 'var(--line-1)'};">
          <div class="panel-head">
            <span style="color:var(--sig-amber);">${this.esc(p.key.toUpperCase())} // ${this.esc(p.title)}</span>
            <span class="badge ${isPatched ? 'badge-emerald' : 'badge-amber'} mono">CURRENT LIMIT: ${this.fmtNum(curLim)} (${this.esc(p.state)})</span>
          </div>
          <div class="panel-content">
            <div class="mono" style="font-size:10.5px;color:var(--sig-cyan);margin-bottom:6px;">${vaInfo} · Target: ${this.esc(p.target_file)}</div>
            <div style="font-size:11.5px;color:var(--txt-1);margin-bottom:10px;">${this.esc(p.notes || "")}</div>
            <div style="display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap;">
              <div style="display:flex;align-items:center;gap:4px;">
                <span class="ctrl-label">PRESETS:</span>
                ${[50, 250, 1000, 5000, 50000].map(val => `<button class="btn btn-xs" onclick="document.getElementById('lim-inp-${p.key}').value=${val}">${this.fmtNum(val)}</button>`).join("")}
              </div>
              <div style="display:flex;align-items:center;gap:6px;">
                <span class="ctrl-label">CUSTOM LIMIT (1..100000):</span>
                <input id="lim-inp-${p.key}" type="number" min="1" max="100000" value="${curLim}" class="f-ctrl" style="width:110px;height:26px;">
                <button class="btn btn-xs btn-amber" onclick="WS.applyPatchUi('${this.esc(p.key)}', Number(document.getElementById('lim-inp-${p.key}').value))">PATCH DLL</button>
                <button class="btn btn-xs" onclick="WS.restorePatchUi('${this.esc(p.key)}')">SURGICAL RESTORE (50)</button>
              </div>
            </div>
          </div>
        </div>
      `;
    }).join("");

    const sortRows = sortPatches.map(p => `
      <tr>
        <td class="mono" style="font-weight:700;color:var(--txt-0);">${this.esc(p.key)}</td>
        <td>${this.esc(p.title || "")}<div class="mono" style="font-size:9.5px;color:var(--txt-2);">${this.esc(p.target_file || "")} @ ${this.esc(p.offset_hex || "")}</div></td>
        <td class="mono"><span class="badge ${p.is_patched ? 'badge-emerald' : 'badge-amber'}">${p.is_patched ? 'PATCHED (SORTABLE)' : 'VANILLA (LOCKED)'}</span></td>
        <td style="text-align:right;">
          <button class="btn btn-xs ${p.is_patched ? '' : 'btn-emerald'}" onclick="WS.applyPatchUi('${this.esc(p.key)}')">${p.is_patched ? 'RE-APPLY' : 'ENABLE SORTING'}</button>
          <button class="btn btn-xs" onclick="WS.restorePatchUi('${this.esc(p.key)}')">RESTORE</button>
        </td>
      </tr>
    `).join("");

    const q = (this.streamedFilter || "").toLowerCase();
    const filteredSt = this.streamedTables.filter(t => !q || String(t.vta_name || "").toLowerCase().includes(q) || String(t.bundle || "").toLowerCase().includes(q) || String(t.binding || "").toLowerCase().includes(q));
    const stRows = filteredSt.slice(0, 260).map(t => {
      const sortable = t.disable_sorting === 0;
      return `<tr>
        <td>
          <div class="mono" style="color:var(--txt-0);font-weight:600;">${this.esc(t.vta_name)}</div>
          <div class="mono" style="font-size:9.5px;color:var(--sig-cyan);">${this.esc(t.binding || t.table_name || "")}</div>
        </td>
        <td class="mono" style="color:var(--txt-2);font-size:10px;">${this.esc(t.bundle)}</td>
        <td class="mono">${this.esc(t.offset_hex)}</td>
        <td class="mono"><span class="badge ${sortable ? 'badge-emerald' : 'badge-crimson'}">${sortable ? '0 (SORTABLE)' : '1 (UNSORTABLE)'}</span></td>
        <td style="text-align:right;">
          <button class="btn btn-xs ${sortable ? 'btn-crimson' : 'btn-emerald'}"
            onclick="WS.toggleStreamedTableSortUi('${this.esc(t.bundle)}', ${t.offset}, ${sortable ? 1 : 0})">
            ${sortable ? 'LOCK SORT (1)' : 'UNLOCK SORT (0)'}
          </button>
        </td>
      </tr>`;
    }).join("");

    box.innerHTML = `
      <div class="tech-grid-2" style="margin-bottom:10px;">
        ${dllCards}
      </div>

      <div class="tech-grid-2">
        <div class="panel-box">
          <div class="panel-head">
            <span>NAMED UNITY VTA TABLE SORTING PATCHES (${sortPatches.length} TABLES)</span>
            <button class="btn btn-xs btn-emerald" onclick="WS.applyAllSortingUi()">ENABLE ALL NAMED SORTING PATCHES</button>
          </div>
          <div class="panel-content">
            <table class="data-grid">
              <thead><tr><th style="width:175px;">PATCH KEY</th><th>TABLE DESCRIPTION & VTA BUNDLE</th><th style="width:140px;">STATUS</th><th style="width:165px;text-align:right;">ACTIONS</th></tr></thead>
              <tbody>${sortRows}</tbody>
            </table>
          </div>
        </div>

        <div class="panel-box">
          <div class="panel-head">
            <span>UNIVERSAL 252 STREAMEDTABLE DISABLESORTING SCANNER (${filteredSt.length} SHOWN)</span>
            <div style="display:flex;gap:6px;align-items:center;">
              <input type="text" placeholder="Filter VTA / binding..." value="${this.esc(this.streamedFilter)}" class="ctrl-input" style="width:150px;height:22px;" oninput="WS.filterStreamedTablesUi(this.value)">
              <button class="btn btn-xs ${this.onlyUnsortableTables ? 'btn-amber' : ''}" onclick="WS.toggleStreamedFilterMode()">
                ${this.onlyUnsortableTables ? 'SHOWING LOCKED ONLY' : 'SHOWING ALL 252 TABLES'}
              </button>
            </div>
          </div>
          <div class="panel-content" style="max-height:480px;overflow:auto;">
            <table class="data-grid">
              <thead><tr><th>VTA ASSET & BINDING</th><th>BUNDLE</th><th style="width:85px;">OFFSET</th><th style="width:120px;">DISABLESORTING</th><th style="width:125px;text-align:right;">LIVE TOGGLE</th></tr></thead>
              <tbody>${stRows}</tbody>
            </table>
          </div>
        </div>
      </div>
    `;
  },

  async applyPatchUi(patchKey, limit = null) {
    this.setBusy(true, `APPLYING BINARY PATCH [${patchKey}]...`);
    try {
      const payload = { key: patchKey };
      if (limit !== null && Number.isFinite(limit)) payload.max_players = Number(limit);
      await this.apiPost("/api/patches/apply", payload);
      this.toast(`Patch [${patchKey}] applied successfully`);
      await this.loadPatchesWorkspace();
    } catch (err) {
      this.setBusy(false, "PATCH FAILED");
      this.toast(err.message, true);
    }
  },

  async restorePatchUi(patchKey) {
    this.setBusy(true, `SURGICALLY RESTORING [${patchKey}]...`);
    try {
      await this.apiPost("/api/patches/restore", { key: patchKey });
      this.toast(`Patch [${patchKey}] restored to original bytes`);
      await this.loadPatchesWorkspace();
    } catch (err) {
      this.setBusy(false, "RESTORE FAILED");
      this.toast(err.message, true);
    }
  },

  async applyAllSortingUi() {
    this.setBusy(true, "APPLYING ALL NAMED SORTING PATCHES...");
    try {
      await this.apiPost("/api/patches/apply-all-sorting", {});
      this.toast("All named sorting patches applied");
      await this.loadPatchesWorkspace();
    } catch (err) {
      this.setBusy(false, "BATCH PATCH FAILED");
      this.toast(err.message, true);
    }
  },

  filterStreamedTablesUi(val) {
    this.streamedFilter = val || "";
    this.renderPatchesWorkspace();
  },

  async toggleStreamedFilterMode() {
    this.onlyUnsortableTables = !this.onlyUnsortableTables;
    const stRes = await this.apiGet(`/api/patches/streamed-tables?only_unsortable=${this.onlyUnsortableTables ? 1 : 0}`);
    this.streamedTables = stRes.tables || [];
    this.renderPatchesWorkspace();
  },

  async toggleStreamedTableSortUi(bundle, offset, disableSorting) {
    this.setBusy(true, `PATCHING STREAMEDTABLE [${bundle} @ ${offset}]...`);
    try {
      await this.apiPost("/api/patches/streamed-table-toggle", {
        bundle,
        offset: Number(offset),
        disable_sorting: Number(disableSorting)
      });
      this.toast(`${bundle} @ 0x${Number(offset).toString(16)} -> ${disableSorting === 0 ? 'SORTABLE (0)' : 'LOCKED (1)'}`);
      const stRes = await this.apiGet(`/api/patches/streamed-tables?only_unsortable=${this.onlyUnsortableTables ? 1 : 0}&refresh=1`);
      this.streamedTables = stRes.tables || [];
      this.renderPatchesWorkspace();
      this.setBusy(false, "STREAMEDTABLE UPDATED");
    } catch (err) {
      this.setBusy(false, "STREAMEDTABLE PATCH FAILED");
      this.toast(err.message, true);
    }
  }
};

document.addEventListener("DOMContentLoaded", () => WS.init());
</script>
</body>
</html>
"""
