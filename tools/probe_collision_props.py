# -*- coding: utf-8 -*-
"""Probe which collision-related props exist on HJianZhuBuildingComponent CDO."""
from __future__ import print_function
import unreal

LOG = "C:/SMTemp/FreeBuildNoCollision/probe_collision_props.txt"
NAMES = [
    "bDoCollisionTest",
    "bUseCollisionJianCeBox",
    "bFilterCollisionJianCeResult",
    "bIfCollidedThenStopBuilding",
    "bUsesKuoZhanJianCeBox",
    "bUsesKuoZhanJianCeBox2",
    "bUseJueSeJianCeBox",
    "bBuildingJianCeAroundJianZhuNum",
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

lines = []
comp = unreal.get_default_object(unreal.load_object(None, "/Script/WS.HJianZhuBuildingComponent"))
lines.append("CDO=%s" % comp)
for n in NAMES:
    try:
        v = comp.get_editor_property(n)
        lines.append("OK %s = %r" % (n, v))
    except Exception as e:
        lines.append("MISSING %s : %s" % (n, str(e).splitlines()[0][:120]))

text = "\n".join(lines) + "\n"
open(LOG, "w", encoding="utf-8").write(text)
unreal.log("[NOCOLLISION_PROBE]\n" + text)
