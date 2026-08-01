# Collision placement notes

## Native stages (from game strings)

Under building placement (`JianZhuBaiFang`):

- `HasDetectedCollision`
- `HasCollidedTeDingJianZhu` / `HasCollidedJianZhuQiang`
- `HasOverlapJianZhuShuWuTree`
- `HasOverlapTerrain`
- Fit / hang / hook / verify cases

These are **native** queries. Overlay mods change BP/CDO **inputs**, not the function bodies.

## Detection boxes vs mesh colliders

Placement blocking is driven mainly by **virtual JianCe boxes** on `HJianZhuBuildingComponent` (e.g. `bUseCollisionJianCeBox`, `CollisionJianCeBoxExtent`), not by “deleting” building mesh colliders. Stripping mesh collision is the wrong target for this mod and can break physics / NPC use.

## CDO levers

See `SETUP.md` for the **current conservative** TRUE/FALSE list.

Especially:

- Turn **off** collision JianCe usage flags
- Keep all `bZhiNeng*` (**只能 = can only**) **FALSE** — never TRUE
- Turn **on** `bYunXuFitEverything` / `bZhiChiBuildOnShuWuTree` (allow), not ZhiNeng variants

## Pitfalls

1. **ZhiNeng in BOOL_TRUE** → “must build underwater / only on terrain / only indoors” style lockouts.
2. **Over-aggressive fit/extent tweaks** → one build blocked essentially all placement; remove `_2_P` from `Content\Paks` to recover.

## Stacking with FreeBuild No Snap

Use `_2_P` alongside FreeBuild `_1_P`. Distinct `_P` names matter for Unreal pak priority. Never overwrite base `WS-WindowsNoEditor.pak`.

## Workshop expectation

Steam Workshop installs under `WS\Mods\...` only. Players still need `INSTALL_OVERLAY.bat` (or equivalent) to copy the overlay pak into `WS\Content\Paks`.
