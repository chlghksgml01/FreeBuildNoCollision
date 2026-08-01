# FreeBuild No Collision — build notes

## Goal

Relax **placement collision / overlap** checks (dense flora, packing closer to walls/objects).

Companion overlay slot:

| Mod | Overlay file |
|---|---|
| FreeBuildNoSnapSupport | `WS-WindowsNoEditor_1_P.pak` |
| FreeBuildNoCollision | `WS-WindowsNoEditor_2_P.pak` |

## Important naming (do not reverse)

- `ZhiChi` (支持) ≈ **support / allow**
- `ZhiNeng` (只能) ≈ **can only (restriction)** → must stay **FALSE**
- `YunXu` (允许) ≈ **allow**
- `JinZhi` / `BuNeng` ≈ **forbid / cannot** → usually **FALSE** to relax

## Conservative property set (current guidance)

Confirmed present on native CDO via probe (names may be missing on some builds — skip if absent).

### Set FALSE

Collision detection boxes:

- `bUseCollisionJianCeBox` (native CDO often **True** — main gate)
- `bFilterCollisionJianCeResult`
- `bUsesKuoZhanJianCeBox` / `bUsesKuoZhanJianCeBox2`
- `bUseJueSeJianCeBox`
- `bBuildingJianCeAroundJianZhuNum`

Restrictions / “only on …” / bans:

- `bZhiNengBuildOnShuWuTree`
- `bZhiNengBuildOnTerrain`
- `bZhiNengBuildUnderWater`
- `bZhiNengBuildInShiNei`
- `bJinZhiBuildUnderWater` / `bJinZhiBuildInShiNei`
- `bBuNengBuildOnZhiBei` (cannot build on vegetation)
- `bForceHookToTerrain` (force snap to terrain / flush-to-ground)

Optional (if baking FreeBuild into the same `_2_P`):

- `bForceHookToMaoDian`, support-chain / ZhiCheng check bools (same as FreeBuild)

### Set TRUE

- `bForceBuildWhenFloating`
- `bYunXuFitEverything` / `bYunXuHangEverything`
- `bZhiChiBuildOnShuWuTree` (**ZhiChi**, not ZhiNeng)
- `bWuShiJianZhuPingTaiBuildXianZhi` (ignore platform build limit) if present

### Do **not** enable casually (broke all placement in one test build)

- `bFitEverythingNoTerrain` / `bHangEverythingNoTerrain`
- `bFitEverythingNoZhiBei` / `bHangEverythingNoZhiBei`
- Zeroing `*JianCeBoxExtent` vectors
- Extreme `MaxFitTerrainSlope` values

### Missing / not on CDO (skip)

Early notes mentioned some names that **probe reported missing**, e.g. `bDoCollisionTest`, `bIfCollidedThenStopBuilding`, `bZhiChiBuildOnPingTai`, `bIgnoreLimitVolumeBuildOnRaftSpace`.

## Native stages (not directly patchable via UGC)

- `UHJianZhuBuildingComponent::HasDetectedCollision`
- Overlap stages: trees / terrain / special collide lists
- Manager gates such as `CanBuildJianZhuMirage`

UGC/overlay can change **serialized defaults** the natives read; it cannot rewrite those C++ functions.

## Pipeline

1. Modkit `WS.uproject`
2. Python patch of `/Game/Blueprints/JianZhu` (editor reflection + save)
3. Cook `/Game/Blueprints/JianZhu`
4. UnrealPak → `WS-WindowsNoEditor_2_P.pak` (+ `.sig`)
5. Install to `WS\Content\Paks` (never overwrite base `WS-WindowsNoEditor.pak`)

After a bad overlay: delete `_2_P` (+ `.sig`) from `Content\Paks` and keep FreeBuild `_1_P` if needed.
