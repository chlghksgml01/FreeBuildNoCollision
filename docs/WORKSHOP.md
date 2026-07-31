# Collision placement notes

## Native stages (from game strings)

Under building placement (`JianZhuBaiFang`):

- `HasDetectedCollision`
- `HasCollidedTeDingJianZhu` / `HasCollidedJianZhuQiang`
- `HasOverlapJianZhuShuWuTree`
- `HasOverlapTerrain`
- Fit / hang / hook / verify cases

## CDO levers we target

See `tools/patch_collision_jianzhu.py`.

Especially relevant to “blocked by other objects”:

- `bDoCollisionTest`
- `bUseCollisionJianCeBox`
- `bIfCollidedThenStopBuilding`

Plant / tree adjacent:

- `bZhiChiBuildOnShuWuTree`
- `bZhiNengBuildOnShuWuTree`

## Stacking with FreeBuild No Snap

Use `_2_P` so both overlays can live in `Content\Paks` without clobbering each other by filename. Load order among `_P` patches still depends on Unreal pak ordering; keep names distinct.
