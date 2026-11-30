"""Movie assembly timeline and offline export contracts."""
from __future__ import annotations
from typing import Any
import math

MOVIE_FORMAT="paulmovie-timeline"
MOVIE_VERSION=1
VIDEO_FORMATS={"webm"}
TRANSITIONS={"cut","fade"}

def new_movie_timeline(title: str="Untitled Movie", fps: int=12, width: int=640,
                       height: int=360, video_format: str="webm") -> dict[str,Any]:
    movie={"format":MOVIE_FORMAT,"format_version":MOVIE_VERSION,"title":title.strip() or "Untitled Movie",
           "fps":fps,"width":width,"height":height,"video_format":video_format,
           "scenes":[],"audio_tracks":[]}
    return movie

def add_movie_scene(movie: dict[str,Any], name: str, frame_files: list[str],
                    duration_per_frame: float|None=None) -> dict[str,Any]:
    if not isinstance(frame_files,list) or not frame_files or any(not isinstance(x,str) or not x.strip() for x in frame_files):
        raise ValueError("A movie scene needs one or more frame file names.")
    scene={"scene_id":f"scene-{len(movie.get('scenes',[]))+1}","name":name.strip() or "Scene",
           "frame_files":list(frame_files),"duration_per_frame":duration_per_frame,"transition":"cut"}
    movie.setdefault("scenes",[]).append(scene)
    return scene

def validate_movie_timeline(movie: dict[str,Any]) -> None:
    if not isinstance(movie,dict) or movie.get("format")!=MOVIE_FORMAT or movie.get("format_version")!=MOVIE_VERSION:
        raise ValueError("Unsupported movie timeline format.")
    if not isinstance(movie.get("title"),str) or not movie["title"].strip():
        raise ValueError("Movie title cannot be empty.")
    if not isinstance(movie.get("fps"),int) or not 1<=movie["fps"]<=30:
        raise ValueError("Movie FPS must be between 1 and 30.")
    if not isinstance(movie.get("width"),int) or not isinstance(movie.get("height"),int) or not (160<=movie["width"]<=1920 and 90<=movie["height"]<=1080):
        raise ValueError("Movie dimensions are outside the supported range.")
    if movie.get("video_format") not in VIDEO_FORMATS:
        raise ValueError("Only WebM export is currently supported.")
    scenes=movie.get("scenes")
    if not isinstance(scenes,list) or not scenes:
        raise ValueError("Movie needs at least one scene.")
    ids=set()
    for scene in scenes:
        if not isinstance(scene,dict) or not scene.get("scene_id") or scene["scene_id"] in ids:
            raise ValueError("Every scene needs a unique scene ID.")
        ids.add(scene["scene_id"])
        if not isinstance(scene.get("frame_files"),list) or not scene["frame_files"]:
            raise ValueError("Every movie scene needs at least one frame.")
        if scene.get("transition","cut") not in TRANSITIONS:
            raise ValueError("Scene transition must be cut or fade.")
        d=scene.get("duration_per_frame")
        if d is not None and (not isinstance(d,(int,float)) or not math.isfinite(d) or d<=0 or d>60):
            raise ValueError("Frame duration must be positive and no more than 60 seconds.")
    tracks=movie.get("audio_tracks",[])
    if not isinstance(tracks,list): raise ValueError("Audio tracks must be a list.")
    audio_ids=set()
    for track in tracks:
        if not isinstance(track,dict) or not track.get("audio_id") or track["audio_id"] in audio_ids:
            raise ValueError("Every audio track needs a unique audio ID.")
        audio_ids.add(track["audio_id"])
        if not isinstance(track.get("file"),str) or not track["file"].strip():
            raise ValueError("Audio track needs a file name.")
        if not isinstance(track.get("start_seconds",0),(int,float)) or track.get("start_seconds",0)<0:
            raise ValueError("Audio start time cannot be negative.")
        if not isinstance(track.get("volume",1),(int,float)) or not 0<=track.get("volume",1)<=2:
            raise ValueError("Audio volume must be from 0 to 2.")
        for fade in ("fade_in_seconds","fade_out_seconds"):
            value=track.get(fade,0)
            if not isinstance(value,(int,float)) or not math.isfinite(value) or value<0 or value>600:
                raise ValueError(f"{fade} must be between 0 and 600 seconds.")
