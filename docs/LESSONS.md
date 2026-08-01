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

### Verified retail test (2026-08-01) — Base-only `_2_P`

Installed beside FreeBuild `_1_P`. Same bool recipe as `tools/patch_base_only.py` (no extent edits).

| Category | Result |
|---|---|
| Floor / wall snap-attach | OK — pieces still attach normally |
| Terrain pieces, walls, roofs, fences | **Overlap OK** vs grass, other buildings, decor, etc. |
| Production / furniture / beds / chests / decor (“기타·생산”) | Still blocked: *건물: 충돌이 감지되었습니다…* |
| Terrain-vs-terrain block (*이곳에는 건축할 수 없습니다*) | Still blocked — **leave as-is** (desired) |

**Why furniture / production still collide (at that time):** `_2_P` only cooked `/Game/Blueprints/JianZhu/Base`.

### Wave 3 (2026-08-01) — remaining decorations / buildings — **installed**

User ask: everything **except** campfire / workbench / chest / furniture folders.

- **Skipped re-patch:** `Base`, `GongZuoTai`, `JiaJu`, `RongQi` (kept from waves 1–2)  
- **Patched:** all other JianZhu folders (`QiTa`, `Tier*`, `Festival`, `Lighting`, `FangYu`, `GameFunction`, …)  
- STATS: scanned 1789, with_comp/patched **1564**, saved **779**  
- Cooked `/Game/Blueprints/JianZhu` (early-stop; some sparse folders incomplete e.g. full `GameFunction`)  
- `_2_P` rebuilt ≈ **9.8 MB / 1804** mount entries — **same size class as the old bad pak**, but **safe bool recipe only** (no zero extents / ZhiNeng TRUE)  
- Installed to `Content\Paks` beside `_1_P`

**Retail verified (2026-08-01 evening):** user confirmed remaining decorations / buildings **work** (overlap placement OK).  
Terrain-vs-terrain block still intentionally left alone from earlier tests.

Script: `tools/patch_rest_wave.py`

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
