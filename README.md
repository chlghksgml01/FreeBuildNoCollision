# FreeBuild No Collision (analysis / WIP)

Experimental Soulmask research: relax **building placement collision / overlap** checks.

Companion: [FreeBuildNoSnapSupport](https://github.com/chlghksgml01/FreeBuildNoSnapSupport).

| Mod | Targets | Overlay |
|---|---|---|
| FreeBuildNoSnapSupport | Snap + support + floating | `WS-WindowsNoEditor_1_P.pak` |
| FreeBuildNoCollision | Collision / overlap (WIP) | `WS-WindowsNoEditor_2_P.pak` |

**No cooked assets or `.pak` files are published here.**

---

## Status (2026-08)

**Partial success + wave 2 installed (2026-08-01):**

- Structure pieces (Base): overlap OK; snap-attach OK; terrain-vs-terrain still blocked (keep).  
- Wave 2 `_2_P` now also includes `GongZuoTai` + `JiaJu` + `RongQi` (~850 KB / 412 entries) — **retest** production / furniture / chests.  
- If some decor still collide → next is likely `QiTa`.  

Full log: **[docs/LESSONS.md](docs/LESSONS.md)**.

### Hard rules learned

1. **`bZhiNeng*` must never be TRUE** (只能 = “can only”).
2. **Never copy `*JianCeBoxExtent` from the native CDO** — native defaults are `(0,0,0)` and wipe per-BP boxes.
3. **Do not** casually enable `FitEverythingNoTerrain` / `NoZhiBei` / zero extents / insane slopes.
4. Prefer **small** overlays (folder waves). A ~1800-file `_2_P` with bad defaults bricks building.
5. If placement dies: delete `_2_P` (+`.sig`) from `Content\Paks`; keep `_1_P` if needed.
6. “Game won’t launch” can be **SteamAPI init failure** — launch from Steam and check `WS.log`.

### Scripts

- `tools/patch_base_only.py` — Base wave  
- `tools/patch_furniture_wave.py` — GongZuoTai / JiaJu / RongQi  
- Older wholesale recipes are **DEPRECATED** (see file headers + LESSONS).

---

## Why separate from FreeBuild?

Collision / dense flora is a different native validation lane (`HasDetectedCollision`, overlaps, …). Same overlay *pipeline*, different property set and much higher risk of breaking vanilla placement.

---

## Repo layout

```text
docs/LESSONS.md   ← trial & error (start here)
SETUP.md          ← conservative flag guidance
docs/WORKSHOP.md  ← short technical notes
mod/              ← UGC metadata / install bats (scaffold)
tools/            ← may lag docs; trust LESSONS + SETUP first
```

---

## High-level reproduction (when ready again)

1. Restore known-good editor Base assets if Modkit tree was corrupted  
2. Patch CDOs with **documented-safe** bools only  
3. Cook a **narrow** CookDir (e.g. Base)  
4. Pack `WS-WindowsNoEditor_2_P.pak` (+`.sig`)  
5. Install beside `_1_P`; never overwrite base `WS-WindowsNoEditor.pak`  
6. If broken → remove `_2_P` immediately  

---

## License

Scripts/docs: MIT. Soulmask / Epic content is not included.
