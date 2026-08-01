# FreeBuild No Collision (analysis / WIP)

Experimental Soulmask mod research: relax **building placement collision / overlap** checks.

Companion to [FreeBuildNoSnapSupport](https://github.com/chlghksgml01/FreeBuildNoSnapSupport) (snap / support / floating).

| Mod | What it targets | Overlay |
|---|---|---|
| FreeBuildNoSnapSupport | Snap + support + floating | `WS-WindowsNoEditor_1_P.pak` |
| FreeBuildNoCollision | Collision / overlap placement blocks | `WS-WindowsNoEditor_2_P.pak` |

Cooked game assets and `.pak` binaries are **not** published here.

---

## Status

**WIP / experimental — not a finished Workshop release.**

What we know so far:

1. Placement “too close / overlapping” is **not** mainly mesh colliders. It uses **virtual detection boxes** (`JianCeBox*`) on `HJianZhuBuildingComponent`, queried by native functions such as `HasDetectedCollision`.
2. Same Modkit pipeline as FreeBuild works in principle: patch JianZhu BP CDOs → cook → `WS-…_2_P.pak` in `Content\Paks`.
3. UGC alone cannot rewrite those native C++ checks; we only change the **inputs** (bools / related props) the checks read.
4. New buildings added in game updates need a **re-patch / re-cook** with this approach (per-BP overlay).

### Pitfalls already hit in testing

| Mistake | What happened |
|---|---|
| Putting `bZhiNeng*` in **TRUE** | `ZhiNeng` (只能) means **“can only …”**, not “allowed to …”. `bZhiNengBuildUnderWater = true` forced “must build underwater” style failures. **Always FALSE (or leave default).** |
| Aggressive extras (`FitEverythingNoTerrain` / `NoZhiBei`, zeroing box extents, huge `MaxFitTerrainSlope`) | One build made **almost all placement fail** (“cannot build here”). Rolled back; treat those as dangerous until proven. |

> Note: early `tools/` scripts in this repo may still list outdated TRUE candidates. **Prefer this README / `SETUP.md` for current guidance.** Scripts will be refreshed later.

---

## Why a separate mod?

FreeBuild proved the overlay pipeline for snap/support/floating. Collision / dense flora / wall-hugging decor is a **different validation lane** (`HasDetectedCollision`, foliage/tree overlap, terrain overlap, …).

---

## Repo layout

```text
mod/          UGC metadata + install bats
tools/        Modkit Python probe/patch scripts (may lag docs)
SETUP.md      Property guidance + pipeline
docs/         Extra notes
```

---

## High-level reproduction

1. Soulmask Modkit: probe, then patch JianZhu CDOs using the **conservative** flag set in `SETUP.md`
2. Cook `/Game/Blueprints/JianZhu`
3. Pack as `WS-WindowsNoEditor_2_P.pak` (+ `.sig`) into `OverlayPaks\`
4. `INSTALL_OVERLAY.bat` → game `WS\Content\Paks` (keep FreeBuild as `_1_P` if used)
5. Enable in Mods menu, restart, test

Never overwrite the base `WS-WindowsNoEditor.pak`.

---

## License

Scripts/docs: MIT (see LICENSE). Soulmask / Epic game content is not included.
