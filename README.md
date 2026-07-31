# FreeBuild No Collision (analysis / WIP)

Experimental Soulmask mod research: relax **building placement collision / overlap** checks.

This is a **companion** to [FreeBuildNoSnapSupport](https://github.com/chlghksgml01/FreeBuildNoSnapSupport) (snap / support / floating).

| Mod | What it targets | Overlay |
|---|---|---|
| FreeBuildNoSnapSupport | Snap + support + floating | `WS-WindowsNoEditor_1_P.pak` |
| FreeBuildNoCollision | Collision / overlap placement blocks | `WS-WindowsNoEditor_2_P.pak` |

Cooked game assets and `.pak` binaries are **not** published here.

---

## Why a separate mod?

FreeBuild No Snap / Support already proved the pipeline:

1. Patch `HJianZhuBuildingComponent` defaults on `/Game/Blueprints/JianZhu` via editor reflection
2. Cook
3. Install as a high-priority `Content\Paks\WS-…_P.pak`

Collision checks are a **different native stage** (`HasDetectedCollision`, foliage/tree overlap, terrain overlap, …). This repo tracks the collision-focused property set and build notes.

---

## Status

**WIP / experimental.** Folder scaffolding + probe/patch scripts exist. A retail `_2_P` overlay still needs a successful Modkit patch → cook → UnrealPak pass and in-game verification.

Native placement still has multiple verification stages; flipping CDO bools may not clear every case (especially dense foliage / special collide lists).

---

## Repo layout

```text
mod/          UGC metadata + install bats
tools/        Modkit Python probe/patch scripts
SETUP.md      Build / install notes
```

---

## High-level reproduction

1. Soulmask Modkit: run `tools/probe_collision_props.py`, then `tools/patch_collision_jianzhu.py`
2. Cook `/Game/Blueprints/JianZhu`
3. Pack as `WS-WindowsNoEditor_2_P.pak` (+ `.sig`) into `OverlayPaks\`
4. `INSTALL_OVERLAY.bat` → game `WS\Content\Paks`
5. Enable in Mods menu, restart, test placement into blocked spots

Never overwrite the base `WS-WindowsNoEditor.pak`.

---

## License

Scripts/docs: MIT (see LICENSE). Soulmask / Epic game content is not included.
