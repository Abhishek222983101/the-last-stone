"""A shot of your own. Change it, then run:  python studio.py mine
Frames count from 0, 30 of them are one second. WZ is the height of the water. x goes right, y goes away from us, z goes up."""
from duel import *
@shot("MY01",0,44)
def my01():
    """They meet. The dragon breathes in, roars, and the camera creeps closer."""
    k=film.k                                                                     # which frame of this shot we are on
    z=ez(0,44,k)                                                                 # goes softly from 0 to 1 over the shot
    base()                                                                       # clean canyon
    # body language: (frame, {bone: (pitch, roll, yaw) in degrees}). Everything between the keys, and every tail and wing, moves by itself
    roar=[(0,{}),(14,{"spine":(-10,0,0),"head":(-14,0,0)}),(20,{"spine":(8,0,0),"jaw":(30,0,0)},"out"),(38,{"jaw":(28,0,0)}),(44,{})]
    dragon(feet(act("A","stand",roar,rot=((0,(0,0,48)),)),"A",(-1.5,.8,WZ)),[(0,FA("glare")),(14,FA("glare")),(20,FA("roar")),(38,FA("roar")),(44,FA("glare"))])
    calm(act("B","stand",loc=lambda f:V(1.35,.6,WZ+.9+.05*math.sin(f*.1)),rot=((0,(0,0,-50)),)),"calm",air_=True)
    cam((.1,-6.3+.9*z,WZ+1.0),(0,.6,WZ+1.75),30,roll=-2+2*z)                      # where it stands, what it looks at, lens in mm
    scene((-.05,.98,.2),1.1,1.05,(-.3,.6,-.7),(.9,.3,-.1),(-.8,.4,-.1),.6)       # sky gap, then the grey, blue and violet lights
    out((3,-.2,.9,0.),(420,300))                                                 # rain, wind and the light on the cliffs
