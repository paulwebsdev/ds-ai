"""Dependency-free rig hierarchy and scene blocking contracts."""
from __future__ import annotations
import math, uuid
from typing import Any

def _v(v, label):
    if not isinstance(v,(list,tuple)) or len(v)!=3 or any(not isinstance(x,(int,float)) or not math.isfinite(x) for x in v):
        raise ValueError(f"{label} must contain three finite numbers.")
    return [float(x) for x in v]

def _rotate(v, r):
    x,y,z=(math.radians(a) for a in r)
    cx,sx,cy,sy,cz,sz=math.cos(x),math.sin(x),math.cos(y),math.sin(y),math.cos(z),math.sin(z)
    a=[v[0],v[1]*cx-v[2]*sx,v[1]*sx+v[2]*cx]
    b=[a[0]*cy+a[2]*sy,a[1],-a[0]*sy+a[2]*cy]
    return [b[0]*cz-b[1]*sz,b[0]*sz+b[1]*cz,b[2]]

def evaluate_rig(rig: dict[str,Any], joint_rotations: dict[str,list[float]]|None=None):
    """Resolve every bone into world position and accumulated Euler rotation."""
    from .rig import validate_rig
    validate_rig(rig)
    rotations=joint_rotations or {}
    bones={b["bone_id"]:b for b in rig["bones"]}
    out={}
    def visit(bid):
        if bid in out:return
        b=bones[bid]; local=_v(b["rest_position"],bid+" rest_position")
        rest=_v(b.get("rest_rotation",[0,0,0]),bid+" rest_rotation")
        joint=_v(rotations.get(bid,[0,0,0]),bid+" joint_rotation")
        rot=[rest[i]+joint[i] for i in range(3)]
        parent=b.get("parent_id")
        if parent is None: out[bid]={"position":local,"rotation":rot};return
        visit(parent); p=out[parent]; off=_rotate(local,p["rotation"])
        out[bid]={"position":[p["position"][i]+off[i] for i in range(3)],
                  "rotation":[p["rotation"][i]+rot[i] for i in range(3)]}
    for bid in bones: visit(bid)
    return out

def new_scene_layout(project_id: str, scene_id: str, name: str="Scene Blocking"):
    if not project_id.strip() or not scene_id.strip(): raise ValueError("Project and scene IDs are required.")
    return {"format":"paul-scene-layout","format_version":1,"layout_id":str(uuid.uuid4()),
            "project_id":project_id,"scene_id":scene_id,"name":name.strip() or "Scene Blocking",
            "environment_id":None,"actors":[],"camera":{"position":[0,2.5,6],"target":[0,1,0],"fov":45},
            "duration_seconds":10.0}

def add_scene_actor(layout, character_id, position=None, rotation=None, scale=1.0):
    if not isinstance(character_id,str) or not character_id.strip(): raise ValueError("Actor character_id is required.")
    actor={"actor_id":str(uuid.uuid4()),"character_id":character_id,
           "position":_v(position or [0,0,0],"Actor position"),"rotation":_v(rotation or [0,0,0],"Actor rotation"),
           "scale":float(scale),"animation":"idle","animation_offset":0.0}
    layout.setdefault("actors",[]).append(actor);return actor

def validate_scene_layout(layout, project):
    if not isinstance(layout,dict) or layout.get("format")!="paul-scene-layout" or layout.get("format_version")!=1:
        raise ValueError("Unsupported scene layout format.")
    if layout.get("project_id")!=project.get("project_id"): raise ValueError("Scene layout belongs to a different project.")
    scenes={s.get("scene_id"):s for s in project.get("scenes",[])}
    if layout.get("scene_id") not in scenes: raise ValueError("Scene layout references an unknown scene.")
    scene=scenes[layout["scene_id"]]; chars={c.get("character_id") for c in project.get("characters",[])}
    envs={e.get("environment_id") for e in project.get("environments",[])}
    env=layout.get("environment_id")
    if env is not None and (env not in envs or scene.get("environment_id")!=env): raise ValueError("Layout environment must match the selected scene.")
    seen=set()
    for a in layout.get("actors",[]):
        aid,cid=a.get("actor_id"),a.get("character_id")
        if not isinstance(aid,str) or not aid or aid in seen: raise ValueError("Actors require unique actor IDs.")
        seen.add(aid)
        if cid not in chars or cid not in set(scene.get("character_ids",[])): raise ValueError(f"Actor {aid} is not a character in the selected scene.")
        _v(a.get("position"),"Actor position");_v(a.get("rotation"),"Actor rotation")
        scale=a.get("scale")
        if not isinstance(scale,(int,float)) or not math.isfinite(scale) or not .1<=scale<=10: raise ValueError("Actor scale must be between 0.1 and 10.")
        if a.get("animation") not in {"idle","walk","run","wave","fight","dance","turn"}: raise ValueError("Unsupported actor animation.")
    d=layout.get("duration_seconds")
    if not isinstance(d,(int,float)) or not math.isfinite(d) or not 0<d<=3600: raise ValueError("Scene duration must be greater than zero and at most one hour.")
    camera=layout.get("camera",{});_v(camera.get("position"),"Camera position");_v(camera.get("target"),"Camera target")
    if not isinstance(camera.get("fov"),(int,float)) or not 10<=camera["fov"]<=120: raise ValueError("Camera FOV must be between 10 and 120 degrees.")
