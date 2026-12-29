"""All 52 sound cues of the film, on the 30 fps frame count. The list itself is in cues.json."""
import json,os
def load(): return json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"cues.json")))
DIPS=[(230,247),(598,618),(1060,1083)]; BW=[(254,259,"P1"),(632,640,"P2"),(1099,1109,"P3")]; REST=(690,749)
