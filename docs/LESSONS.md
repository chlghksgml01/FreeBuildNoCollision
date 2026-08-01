# Lessons learned (trial & error log)

Living notes from building FreeBuild No Collision. **Not a finished mod.**

Companion: [FreeBuildNoSnapSupport](https://github.com/chlghksgml01/FreeBuildNoSnapSupport).

---

## Goal

Relax placement blocks when pieces / flora sit too close (dense gardens, hug walls).  
Not: delete mesh colliders. Not: hook native C++.

---

## What placement actually is

| Layer | Role |
|---|---|
| Virtual **JianCe** boxes on `HJianZhuBuildingComponent` | Config: `bUseCollisionJianCeBox`, `CollisionJianCeBoxExtent`, … |
| Native queries | e.g. `HasDetectedCollision`, tree/terrain overlap stages |
| Manager gates | e.g. `CanBuildJianZhuMirage` |

UGC / `_P` overlays can change **serialized BP defaults**. They cannot rewrite native function bodies.  
So new buildings from game updates need a **re-patch** with the per-BP approach.

---

## Pipeline that works for FreeBuild (snap/support)

1. Modkit: `set_editor_property` on JianZhu CDOs + save  
2. Cook  
3. `WS-WindowsNoEditor_1_P.pak` → `Content\Paks` (never overwrite base `WS-WindowsNoEditor.pak`)  
4. Steam Workshop still needs `INSTALL_OVERLAY.bat` (Workshop only fills `Mods\`)

FreeBuild `_1_P` ≈ **432** files — relatively small, proven in retail.

---

## Failures (chronological)

### 1) `ZhiNeng*` in BOOL_TRUE

- `ZhiNeng` (只能) = **“can only …”**, not “allowed to …”.
- `bZhiNengBuildUnderWater = true` → “must build underwater” / broken foundations.
- **Rule:** all `bZhiNeng*` stay **FALSE**. Use `bZhiChi*` / `bYunXu*` for allows.

Community catch on the public notes: thank you — early docs/scripts were wrong here.

### 2) Aggressive “kitchen sink” flags

Enabled together (bad):

- `bFitEverythingNoTerrain` / `bHangEverythingNoTerrain`
- `bFitEverythingNoZhiBei` / `bHangEverythingNoZhiBei`
- Zeroing `*JianCeBoxExtent`
- Extreme `MaxFitTerrainSlope`

**Result:** almost all placement → “cannot build here”. Remove `_2_P` to recover (keep FreeBuild `_1_P`).

### 3) “Conservative” rebuild still broken

Modkit assets still carried leftovers from (2). Re-cooking without **explicitly clearing** leftovers baked the poison again.

### 4) “Restore extents from native CDO” — critical bug

Native `HJianZhuBuildingComponent` CDO extents probe as **`(0,0,0)`**.  
Per-building boxes live on **BP overrides**.

Copying native → BP **wiped every building’s detection volume to zero** (same class of failure as deliberate zeroing).

### 5) Blast radius too large

Broken collision `_2_P` ≈ **1800+** JianZhu files vs FreeBuild’s **~432**.  
One bad default × thousands of assets = total build lockout.

### 6) Launch “won’t start” red herring

Some short sessions exited with `SteamAPI failed to initialize` / `AppId: 0` → `RequestExit`.  
That’s **Steam not attached** (run from Steam library), not necessarily a bad pak. Confirm with log before blaming overlays.

---

## Recovery rules

1. Delete `WS-WindowsNoEditor_2_P.pak` (+ `.sig`) from `Content\Paks`.  
2. Keep FreeBuild `_1_P` if snap/support still wanted.  
3. Prefer restoring editor Base from `FreeBuildNoSnapSupport/Backup_Base_Original` before more experiments.  
4. **Do not** write extents from native CDO. **Do not** touch extents until we have a known-good per-asset source.  
5. Next experiments: **Base-only** (or fewer) cooked files; change **one** bool at a time; never auto-install a huge cook.

---

## Current direction (after reset)

### Done locally (2026-08-01) — not installed to game yet

1. Restored editor `JianZhu/Base` from FreeBuild `Backup_Base_Original`.  
2. Ran `tools/patch_base_only.py` (bools + FreeBuild-style distances only; **no** extent edits; ZhiNeng stays FALSE).  
   - STATS: scanned/patched 139 assets with building comps; saved 68 packages.  
3. Cooked `/Game/Blueprints/JianZhu/Base` (early-stop after ~65/69 Base `.uasset` freshly cooked — dependency cook was exploding).  
4. Built a **small** `WS-WindowsNoEditor_2_P.pak` (~221 KB, **130** mount entries / 65 uassets) under `C:\SMTemp\FreeBuildNoCollision\PakCooked\`.  
5. **Not** copied into retail `Content\Paks` — game still has base + `_1_P` only.

### Still to do when testing

1. Manually install that tiny `_2_P` (+`.sig`) beside `_1_P`.  
2. If normal build breaks → delete `_2_P` immediately.  
3. If OK, measure whether dense flora / overlap placement actually improves.  
4. Only then expand beyond Base (and finish cooking any missing Base assets if needed).

Candidate collision lever (unproven alone): `bUseCollisionJianCeBox = false` — may itself break placement; this Base-only pak is the controlled test.

---

## Naming cheat-sheet

| Prefix | Meaning | Typical action |
|---|---|---|
| `ZhiChi` (支持) | support / allow | TRUE to allow |
| `ZhiNeng` (只能) | can only (restrict) | keep FALSE |
| `YunXu` (允许) | allow | TRUE carefully |
| `JinZhi` / `BuNeng` | forbid / cannot | FALSE to relax |

---

## What this repo ships

Docs + research scripts. **No** cooked assets / `.pak` / `.sig`.
