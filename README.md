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

**Partial success (2026-08-01):** Base-only `_2_P` beside FreeBuild `_1_P`.

- Structure pieces (floor/wall/roof/fence/terrain pieces): **overlap placement works**; snap-attach still OK.  
- Production / furniture / chests / beds / decor: still *충돌이 감지되었습니다* (not in Base cook).  
- Terrain-vs-terrain block: still present — leave alone.  

Full postmortem + next folders: **[docs/LESSONS.md](docs/LESSONS.md)**.

### Hard rules learned

1. **`bZhiNeng*` must never be TRUE** (只能 = “can only”).
2. **Never copy `*JianCeBoxExtent` from the native CDO** — native defaults are `(0,0,0)` and wipe per-BP boxes.
3. **Do not** casually enable `FitEverythingNoTerrain` / `NoZhiBei` / zero extents / insane slopes.
4. Prefer **small** overlays (Base-first). A ~1800-file `_2_P` with bad defaults bricks building.
5. If placement dies: delete `_2_P` (+`.sig`) from `Content\Paks`; keep `_1_P` if needed.
6. “Game won’t launch” can be **SteamAPI init failure** — launch from Steam and check `WS.log`.

### Next

Expand the **same safe bool recipe** to `GongZuoTai` / `JiaJu` / `RongQi` (then `QiTa` if needed) — not a full JianZhu dump.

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
