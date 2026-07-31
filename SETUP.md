# FreeBuild No Collision — build notes

## Goal
Relax **placement collision / overlap** checks so buildings can be placed even when blocked by other objects.

Companion to FreeBuild No Snap / Support (different overlay slot):

| Mod | Overlay file |
|---|---|
| FreeBuildNoSnapSupport | `WS-WindowsNoEditor_1_P.pak` |
| FreeBuildNoCollision | `WS-WindowsNoEditor_2_P.pak` |

## Candidate properties (`HJianZhuBuildingComponent`)

Disable:
- `bDoCollisionTest`
- `bUseCollisionJianCeBox`
- `bFilterCollisionJianCeResult`
- `bIfCollidedThenStopBuilding`
- `bUsesKuoZhanJianCeBox` / `bUsesKuoZhanJianCeBox2`
- `bUseJueSeJianCeBox`
- `bBuildingJianCeAroundJianZhuNum`

Enable:
- `bYunXuFitEverything` / `bYunXuHangEverything`
- `bZhiChiBuildOnShuWuTree` / `bZhiNengBuildOnShuWuTree`
- `bZhiChiBuildOnPingTai` / `bZhiNengBuildOnTerrain`
- `bZhiNengBuildUnderWater` / `bZhiNengBuildInShiNei`
- `bIgnoreLimitVolumeBuildOnRaftSpace`

Game also has native placement stages (`HasDetectedCollision`, `HasOverlapJianZhuShuWuTree`, …). Flags above are the BP/CDO levers we can reach via Modkit reflection; not every native check is guaranteed covered.

## Pipeline

1. Modkit open `WS.uproject`
2. Run Python:
   - `C:\SMTemp\FreeBuildNoCollision\scripts\probe_collision_props.py`
   - `C:\SMTemp\FreeBuildNoCollision\scripts\patch_collision_jianzhu.py`
3. Cook `/Game/Blueprints/JianZhu`
4. UnrealPak → `WS-WindowsNoEditor_2_P.pak` (+ `.sig`) into `OverlayPaks\`
5. `INSTALL_OVERLAY.bat` copies into game `WS\Content\Paks`

Never UnrealPak-create over base `WS-WindowsNoEditor.pak`.
