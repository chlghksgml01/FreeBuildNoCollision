# FreeBuild No Collision — setup / flag guidance

Read **[docs/LESSONS.md](docs/LESSONS.md)** first (postmortem).

## Overlay slots

| Mod | File |
|---|---|
| FreeBuildNoSnapSupport | `WS-WindowsNoEditor_1_P.pak` |
| FreeBuildNoCollision | `WS-WindowsNoEditor_2_P.pak` |

## Absolute don’ts

- `bZhiNeng* = true` (只能 = can only)
- Copy `*JianCeBoxExtent` from **native** CDO (values are `(0,0,0)`)
- Zero extents on purpose
- `FitEverythingNoTerrain` / `HangEverythingNoTerrain` / `*NoZhiBei` without a tiny controlled test
- Huge “kitchen sink” `_2_P` over all of JianZhu after corrupting Modkit assets

## Safer experiment shape

1. Restore `JianZhu/Base` from FreeBuild `Backup_Base_Original` if needed  
2. Bool-only patch on **Base**  
3. Cook `/Game/Blueprints/JianZhu/Base` only  
4. Small `_2_P`; test; delete immediately if vanilla placement breaks  

## Candidate FALSE (collision lane)

- `bUseCollisionJianCeBox` (unproven alone — may break placement)
- `bFilterCollisionJianCeResult`
- `bUsesKuoZhanJianCeBox` / `…2`
- `bUseJueSeJianCeBox`
- `bBuildingJianCeAroundJianZhuNum`
- all `bZhiNeng*`
- optional FreeBuild snap/support bools if baking into same pak

## Candidate TRUE

- `bForceBuildWhenFloating`
- `bYunXuFitEverything` / `bYunXuHangEverything` — only after Base-only proof
- `bZhiChiBuildOnShuWuTree` (ZhiChi, not ZhiNeng)

## Recover game

Delete `Content\Paks\WS-WindowsNoEditor_2_P.pak` (+ `.sig`). Keep `_1_P` for FreeBuild.
