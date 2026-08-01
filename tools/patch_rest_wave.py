# -*- coding: utf-8 -*-
"""
Wave 3: all remaining JianZhu placeables EXCEPT GongZuoTai / JiaJu / RongQi
(campfire / workbench / chest / furniture — already in wave 2).
Base already patched — skipped here.
Same safe recipe: no extent edits, no ZhiNeng True, no NoTerrain kitchen-sink.
"""
from __future__ import print_function
import unreal
import traceback

LOG_PATH = "C:/SMTemp/FreeBuildNoCollision/patch_rest_wave_log.txt"
SKIP = set([
    "Base",
    "GongZuoTai",
    "JiaJu",
    "RongQi",
])
ROOT = "/Game/Blueprints/JianZhu"

BOOL_FALSE = [
    "bUseCollisionJianCeBox",
    "bFilterCollisionJianCeResult",
    "bUsesKuoZhanJianCeBox",
    "bUsesKuoZhanJianCeBox2",
    "bUseJueSeJianCeBox",
    "bBuildingJianCeAroundJianZhuNum",
    "bZhiNengBuildOnShuWuTree",
    "bZhiNengBuildOnTerrain",
    "bZhiNengBuildUnderWater",
    "bZhiNengBuildInShiNei",
    "bForceHookToMaoDian",
    "bXuYaoZhiChengDiJiInHookChain",
    "bXuYaoZhiChengDiJiInHookChainZ",
    "bCheckZhiChengWhenHooked",
    "bUseZhiChengJianCeBox",
    "bJianCeMultiZhiCheng",
    "bCheckGuanJieWhenHooked",
]
BOOL_TRUE = [
    "bForceBuildWhenFloating",
]
FLOAT_HUGE = [
    "MaxNearbyZhiChengDiJiDistance",
    "MaxNearbyZhiChengDiJiDistanceZ",
    "MaxJianZhuHookDistance",
]
TARGET = 1000000.0

OUT = []
STATS = {"scanned": 0, "with_comp": 0, "patched": 0, "saved": 0, "failed": 0, "skipped": 0, "folders": 0}


def log(m):
    OUT.append(str(m))
    try:
        unreal.log("[REST_WAVE] " + str(m))
    except Exception:
        pass


def flush():
    open(LOG_PATH, "w", encoding="utf-8").write("\n".join(OUT) + "\n")


def safe_get(o, n):
    try:
        return True, o.get_editor_property(n)
    except Exception as e:
        return False, str(e).splitlines()[0][:100]


def safe_set(o, n, v):
    try:
        o.set_editor_property(n, v)
        return True
    except Exception:
        return False


def is_building_comp(c):
    try:
        return "JianZhuBuilding" in c.get_class().get_name()
    except Exception:
        return False


def mark_dirty(o):
    try:
        if hasattr(o, "modify"):
            o.modify()
    except Exception:
        pass
    try:
        p = o.get_outermost()
        if p is not None and hasattr(p, "set_dirty_flag"):
            p.set_dirty_flag(True)
        return p
    except Exception:
        return None


def apply(comp):
    ch = False
    for n in BOOL_FALSE:
        ok, before = safe_get(comp, n)
        if not ok:
            continue
        if safe_set(comp, n, False):
            log("    %s: %r -> False" % (n, before))
            ch = True
    for n in BOOL_TRUE:
        ok, before = safe_get(comp, n)
        if not ok:
            continue
        if safe_set(comp, n, True):
            log("    %s: %r -> True" % (n, before))
            ch = True
    for n in FLOAT_HUGE:
        ok, before = safe_get(comp, n)
        if not ok:
            continue
        if safe_set(comp, n, float(TARGET)):
            log("    %s: %r -> %s" % (n, before, TARGET))
            ch = True
    return ch


def list_subfolders():
    ar = unreal.AssetRegistryHelpers.get_asset_registry()
    # discover via asset paths under ROOT
    assets = list(ar.get_assets_by_path(ROOT, recursive=False))
    # also list known folders from filesystem-like package paths
    names = []
    try:
        # get_assets_by_path with recursive False returns assets in folder; for subfolders use
        pass
    except Exception:
        pass
    # Hardcode discovery: scan recursive all and group by second path segment
    all_a = list(ar.get_assets_by_path(ROOT, recursive=True))
    folders = set()
    for a in all_a:
        try:
            path = str(a.get_editor_property("package_name"))
        except Exception:
            path = str(a.package_name)
        # /Game/Blueprints/JianZhu/Folder/...
        parts = path.strip("/").split("/")
        # Game Blueprints JianZhu Folder ...
        if len(parts) >= 4 and parts[2] == "JianZhu":
            folders.add(parts[3])
    return sorted(folders)


def patch_path(scan_path, pkgs):
    ar = unreal.AssetRegistryHelpers.get_asset_registry()
    assets = list(ar.get_assets_by_path(scan_path, recursive=True))
    log("SCAN %s assets=%d" % (scan_path, len(assets)))
    for a in assets:
        STATS["scanned"] += 1
        try:
            path = str(a.get_editor_property("package_name"))
        except Exception:
            path = str(a.package_name)
        bp = unreal.load_asset(path)
        if bp is None:
            STATS["failed"] += 1
            continue
        try:
            gen = bp.get_editor_property("generated_class")
        except Exception:
            gen = None
        if gen is None:
            try:
                gen = bp.generated_class()
            except Exception:
                gen = None
        if gen is None:
            leaf = path.split("/")[-1]
            gen = unreal.load_object(None, path + "." + leaf + "_C")
        if gen is None:
            STATS["skipped"] += 1
            continue
        cdo = unreal.get_default_object(gen)
        try:
            comps = list(cdo.get_components_by_class(unreal.ActorComponent) or [])
        except Exception:
            comps = []
        targets = [c for c in comps if is_building_comp(c)]
        if not targets:
            STATS["skipped"] += 1
            continue
        STATS["with_comp"] += 1
        log("PATCH %s" % path)
        anyc = False
        for c in targets:
            if apply(c):
                anyc = True
            mark_dirty(c)
        try:
            scs = bp.get_editor_property("simple_construction_script")
            nodes = scs.get_editor_property("all_nodes") if scs else None
            if nodes:
                for node in nodes:
                    try:
                        tmpl = node.get_editor_property("component_template")
                    except Exception:
                        tmpl = None
                    if tmpl is not None and is_building_comp(tmpl):
                        if apply(tmpl):
                            anyc = True
                        mark_dirty(tmpl)
        except Exception:
            pass
        mark_dirty(cdo)
        pkg = mark_dirty(bp)
        if anyc:
            STATS["patched"] += 1
            if pkg:
                pkgs.append(pkg)
        if STATS["patched"] % 25 == 0:
            flush()


def main():
    log("==== rest wave (all JianZhu except Base/GongZuoTai/JiaJu/RongQi) ====")
    ar = unreal.AssetRegistryHelpers.get_asset_registry()
    try:
        ar.search_all_assets(True)
    except Exception:
        pass
    folders = list_subfolders()
    log("discovered folders: %s" % ", ".join(folders))
    pkgs = []
    for name in folders:
        if name in SKIP:
            log("SKIP folder %s" % name)
            continue
        STATS["folders"] += 1
        patch_path(ROOT + "/" + name, pkgs)
        flush()
    seen = set()
    uniq = []
    for p in pkgs:
        try:
            k = p.get_path_name()
        except Exception:
            k = id(p)
        if k in seen:
            continue
        seen.add(k)
        uniq.append(p)
    log("Saving %d" % len(uniq))
    ok = unreal.EditorLoadingAndSavingUtils.save_packages(uniq, only_dirty=False)
    log("save -> %s" % ok)
    if ok:
        STATS["saved"] = len(uniq)
    log("STATS %s" % STATS)
    log("==== done ====")
    flush()


try:
    main()
except Exception:
    log("FATAL:\n%s" % traceback.format_exc())
    flush()
    raise
