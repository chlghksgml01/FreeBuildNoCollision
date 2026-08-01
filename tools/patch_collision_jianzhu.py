# DEPRECATED / UNSAFE as a wholesale recipe.
# See docs/LESSONS.md and tools/patch_base_only.py for the current Base-only approach.
# Especially: never set bZhiNeng* = True; never copy JianCe extents from native CDO.
# -*- coding: utf-8 -*-
"""
Patch /Game/Blueprints/JianZhu HJianZhuBuildingComponent collision / overlap placement checks.
Companion to FreeBuildNoSnapSupport (snap/support/floating).

Target overlay name when packed: WS-WindowsNoEditor_2_P.pak
(so it can stack after FreeBuild's _1_P).
"""
from __future__ import print_function
import unreal
import traceback

LOG_PATH = "C:/SMTemp/FreeBuildNoCollision/patch_collision_log.txt"
SCAN_PATH = "/Game/Blueprints/JianZhu"

# Collision / stop-on-hit style checks -> disable
BOOL_FALSE = [
    "bDoCollisionTest",
    "bUseCollisionJianCeBox",
    "bFilterCollisionJianCeResult",
    "bIfCollidedThenStopBuilding",
    "bUsesKuoZhanJianCeBox",
    "bUsesKuoZhanJianCeBox2",
    "bUseJueSeJianCeBox",
    "bBuildingJianCeAroundJianZhuNum",
]

# Allow build on / through more surfaces (adjacent to "object in the way")
BOOL_TRUE = [
    "bYunXuFitEverything",
    "bYunXuHangEverything",
    "bZhiChiBuildOnShuWuTree",
    "bZhiNengBuildOnShuWuTree",
    "bZhiChiBuildOnPingTai",
    "bZhiNengBuildOnTerrain",
    "bZhiNengBuildUnderWater",
    "bZhiNengBuildInShiNei",
    "bIgnoreLimitVolumeBuildOnRaftSpace",
]

OUT = []
STATS = {
    "scanned": 0,
    "bp_loaded": 0,
    "with_comp": 0,
    "patched": 0,
    "saved": 0,
    "failed": 0,
    "skipped_no_comp": 0,
    "props_ok": 0,
    "props_missing": 0,
}


def log(msg):
    line = str(msg)
    OUT.append(line)
    try:
        unreal.log("[NOCOLLISION_PATCH] " + line)
    except Exception:
        pass


def flush_log():
    try:
        with open(LOG_PATH, "w", encoding="utf-8") as f:
            f.write("\n".join(OUT))
            f.write("\n")
    except Exception as e:
        try:
            unreal.log_error("[NOCOLLISION_PATCH] log write failed: %s" % e)
        except Exception:
            pass


def safe_get(obj, name):
    try:
        return True, obj.get_editor_property(name)
    except Exception as e:
        return False, str(e).splitlines()[0][:160]


def safe_set(obj, name, value):
    try:
        obj.set_editor_property(name, value)
        return True, None
    except Exception as e:
        return False, str(e).splitlines()[0][:160]


def class_name_of(obj):
    try:
        return obj.get_class().get_name()
    except Exception:
        return "?"


def is_jianzhu_building_comp(comp):
    cn = class_name_of(comp)
    if "JianZhuBuilding" in cn:
        return True
    try:
        native = unreal.load_object(None, "/Script/WS.HJianZhuBuildingComponent")
        if native and comp.get_class().is_child_of(native):
            return True
    except Exception:
        pass
    return False


def collect_components(actor_cdo):
    comps = []
    try:
        found = actor_cdo.get_components_by_class(unreal.ActorComponent)
        if found:
            comps.extend(list(found))
    except Exception as e:
        log("    get_components_by_class failed: %s" % e)
    return comps


def patch_comp(comp, bp_path):
    changed = 0
    for name in BOOL_FALSE:
        ok, old = safe_get(comp, name)
        if not ok:
            STATS["props_missing"] += 1
            continue
        STATS["props_ok"] += 1
        if old is True or old == 1:
            sok, err = safe_set(comp, name, False)
            if sok:
                log("    %s: %r -> False" % (name, old))
                changed += 1
            else:
                log("    FAIL set %s: %s" % (name, err))
        else:
            # still force False for consistency
            sok, err = safe_set(comp, name, False)
            if sok and old is not False:
                log("    %s: %r -> False" % (name, old))
                changed += 1

    for name in BOOL_TRUE:
        ok, old = safe_get(comp, name)
        if not ok:
            STATS["props_missing"] += 1
            continue
        STATS["props_ok"] += 1
        sok, err = safe_set(comp, name, True)
        if sok:
            if old is not True:
                log("    %s: %r -> True" % (name, old))
                changed += 1
        else:
            log("    FAIL set %s: %s" % (name, err))
    return changed


def get_bp_generated_class(bp):
    try:
        return bp.generated_class()
    except Exception:
        pass
    try:
        return bp.get_editor_property("generated_class")
    except Exception:
        return None


def patch_blueprint(asset_data):
    STATS["scanned"] += 1
    path = str(asset_data.package_name)
    try:
        bp = unreal.load_asset(path)
    except Exception as e:
        STATS["failed"] += 1
        log("LOAD FAIL %s: %s" % (path, e))
        return

    if bp is None:
        STATS["failed"] += 1
        log("LOAD NULL %s" % path)
        return

    STATS["bp_loaded"] += 1
    gen = get_bp_generated_class(bp)
    if gen is None:
        STATS["skipped_no_comp"] += 1
        return

    try:
        cdo = unreal.get_default_object(gen)
    except Exception as e:
        STATS["failed"] += 1
        log("CDO FAIL %s: %s" % (path, e))
        return

    comps = [c for c in collect_components(cdo) if is_jianzhu_building_comp(c)]
    if not comps:
        STATS["skipped_no_comp"] += 1
        return

    STATS["with_comp"] += 1
    total = 0
    for comp in comps:
        total += patch_comp(comp, path)

    if total > 0:
        STATS["patched"] += 1
        try:
            unreal.EditorAssetLibrary.mark_package_dirty(path)
        except Exception:
            try:
                pkg = bp.get_outer()
                # fallback: mark via save later
                pass
            except Exception:
                pass
        log("PATCHED %s (%d field writes)" % (path, total))


def save_dirty():
    try:
        # Prefer loading-and-saving utils if available
        pkgs = unreal.EditorLoadingAndSavingUtils.get_dirty_content_packages()
        if pkgs:
            ok = unreal.EditorLoadingAndSavingUtils.save_packages(pkgs, False)
            STATS["saved"] = len(pkgs) if ok else 0
            log("save_packages dirty=%d ok=%s" % (len(pkgs), ok))
            return
    except Exception as e:
        log("get_dirty/save via LoadingAndSavingUtils failed: %s" % e)

    try:
        unreal.EditorAssetLibrary.save_directory(SCAN_PATH, only_if_is_dirty=True, recursive=True)
        log("save_directory fallback used")
    except Exception as e:
        log("save_directory failed: %s" % e)


def main():
    log("=== FreeBuildNoCollision vanilla JianZhu patch ===")
    log("SCAN %s" % SCAN_PATH)
    try:
        ar = unreal.AssetRegistryHelpers.get_asset_registry()
        assets = ar.get_assets_by_path(SCAN_PATH, recursive=True)
    except Exception as e:
        log("AssetRegistry failed: %s" % e)
        flush_log()
        return

    bps = [a for a in assets if str(a.asset_class) in ("Blueprint", "WidgetBlueprint") or "Blueprint" in str(a.asset_class)]
    # Also include by class path check
    if not bps:
        bps = list(assets)

    log("assets=%d" % len(bps))
    for a in bps:
        try:
            # only Blueprints
            ac = str(getattr(a, "asset_class_path", None) or getattr(a, "asset_class", ""))
            if "Blueprint" not in ac and str(a.asset_class) not in ("Blueprint",):
                # soft filter: package under JianZhu often has many types
                name = str(a.asset_name)
                if not name.startswith("BP_"):
                    continue
            patch_blueprint(a)
        except Exception:
            STATS["failed"] += 1
            log("EXC %s\n%s" % (a.package_name, traceback.format_exc()))

    save_dirty()
    log("STATS %s" % STATS)
    flush_log()
    log("DONE log=%s" % LOG_PATH)


main()
