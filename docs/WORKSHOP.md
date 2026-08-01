# Collision placement notes

See **[LESSONS.md](LESSONS.md)** for the full trial-and-error log.

## Native stages

- `HasDetectedCollision`
- `HasCollidedTeDingJianZhu` / `HasCollidedJianZhuQiang`
- `HasOverlapJianZhuShuWuTree` / `HasOverlapTerrain`
- Fit / hang / hook / verify cases

Overlay changes BP inputs; it does not patch these C++ bodies.

## Detection boxes ≠ mesh colliders

Placement uses virtual JianCe config on `HJianZhuBuildingComponent`.  
Deleting mesh collision is the wrong approach and breaks physics / NPC use.

## Stacking

`_1_P` = FreeBuild snap/support (working).  
`_2_P` = collision experiments (currently unsafe for wholesale release).

Never overwrite base `WS-WindowsNoEditor.pak`.
