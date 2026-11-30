"""Deterministic, offline story-to-production outline assistance.

This creates an editable first-pass outline from a creator's premise. It is
template/rule based and does not call a hosted or neural language model.
"""
from __future__ import annotations
from typing import Any
from .story import GENRES, new_story, new_beat, add_storyboard_panel, validate_story

_BEATS={
"adventure":[("A world worth exploring","Introduce the protagonist, their everyday world and the possibility of a journey.", "establishing"),
("The call to action","A discovery or urgent event forces the protagonist to choose a direction.", "wide"),
("A dangerous crossing","The characters enter unfamiliar territory and face the first serious obstacle.", "over_shoulder"),
("The plan breaks","A setback reveals the true scale of the danger and tests the group.", "medium"),
("The decisive confrontation","The protagonist acts on what they have learned and faces the central threat.", "wide"),
("A changed horizon","Resolve the immediate conflict and show how the characters or world have changed.", "close_up")],
"comedy":[("An ordinary day goes wrong","Introduce the lead and a simple goal that quickly becomes complicated.", "establishing"),
("A ridiculous solution","The lead chooses an overconfident shortcut that creates new trouble.", "medium"),
("The misunderstanding grows","A small mistake spreads through the group and raises the comic stakes.", "two_shot"),
("Everything gets tangled","The plan collapses in a chain of escalating complications.", "wide"),
("The big reveal","The truth comes out during the most chaotic moment.", "close_up"),
("A funny new normal","The characters recover, learn a small lesson and land on a final comic beat.", "two_shot")],
"supernatural":[("A strange sign","Establish the community and an unsettling event that should not be possible.", "establishing"),
("The warning is ignored","The lead investigates despite a warning from someone who knows the old stories.", "close_up"),
("The hidden boundary","The group discovers evidence of a force beyond the ordinary world.", "wide"),
("The presence answers","The supernatural threat makes itself known and changes the rules.", "over_shoulder"),
("Face the unseen","The lead confronts the source of the disturbance using courage and knowledge.", "wide"),
("Dawn after the mystery","The immediate danger passes, but one detail hints that the mystery is not over.", "close_up")],
"romance":[("An unexpected meeting","Introduce two characters whose goals or worlds initially seem far apart.", "establishing"),
("A reason to meet again","A shared task creates a genuine connection.", "two_shot"),
("Growing trust","Small moments reveal vulnerability and deepen the bond.", "medium"),
("The misunderstanding","A fear, secret or outside pressure threatens the connection.", "close_up"),
("A brave choice","One character takes an honest step toward the other.", "two_shot"),
("A new beginning","Resolve the emotional question with a meaningful shared choice.", "close_up")],
"action":[("The threat appears","Establish the stakes and show the danger approaching.", "establishing"),
("The mission begins","The lead commits to a difficult objective.", "wide"),
("First clash","The team meets resistance and discovers the opposition's strength.", "wide"),
("The setback","A costly reversal forces a new strategy.", "medium"),
("Final push","The lead takes a decisive risk in the climax.", "wide"),
("Aftermath","Show the consequences and the next possibility.", "establishing")],
}
_DEFAULT=[("Opening image","Establish the protagonist, setting and central dramatic question.","establishing"),("Inciting event","An event disrupts the ordinary world and creates a goal.","wide"),("First obstacle","The protagonist takes action and meets resistance.","medium"),("Midpoint turn","New information changes the meaning or stakes of the goal.","close_up"),("Climax","The protagonist makes the decisive choice and faces the central conflict.","wide"),("Resolution","Resolve the main question and leave a memorable final image.","establishing")]

def generate_story_outline(title: str, premise: str, genre: str="adventure", character_ids: list[str]|None=None,
                           duration_minutes: float=5, setting: str="") -> dict[str,Any]:
    if not isinstance(premise,str) or not premise.strip(): raise ValueError("A story premise is required.")
    genre=genre.lower().strip()
    if genre not in GENRES: raise ValueError(f"Unsupported genre: {genre}")
    if not isinstance(duration_minutes,(int,float)) or not 1<=duration_minutes<=60: raise ValueError("Duration must be from 1 to 60 minutes.")
    ids=character_ids or []
    if len(ids)!=len(set(ids)) or any(not isinstance(x,str) or not x.strip() for x in ids): raise ValueError("Character IDs must be unique non-empty strings.")
    story=new_story(title or "Untitled Story",genre,premise.strip())
    story["setting"]=setting.strip()
    story["characters"]=[{"character_id":x} for x in ids]
    templates=_BEATS.get(genre,_DEFAULT)
    per_scene=round(duration_minutes*60/len(templates),2)
    for i,(name,description,shot) in enumerate(templates):
        act=1 if i<2 else 2 if i<4 else 3
        beat=new_beat(name,description,act)
        beat["location"]=setting.strip() or "Story location"
        beat["scene_heading"]=f"{beat['location'].upper()} - {'DAY' if i in (0,2,4) else 'NIGHT'}"
        beat["time_of_day"]="DAY" if i in (0,2,4) else "NIGHT"
        beat["action"]=f"{description} Story premise: {premise.strip()}"
        beat["duration_seconds"]=per_scene
        beat["production_note"]="Draft beat generated offline. Rewrite details, dialogue and continuity before production."
        add_storyboard_panel(beat,shot,description,max(1,round(per_scene*.35,2)),"Establish clear geography, character intention and readable action.")
        story["scenes"].append(beat)
    validate_story(story)
    return story
