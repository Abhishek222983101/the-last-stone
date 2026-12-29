# How it was made

[**▶ Watch the film first**](https://x.com/abhishekislinux/status/2137933303508574518)

The whole path from an empty folder to a finished film, with the reasons and the mistakes. It took three days, 27 to 29 December 2026, on one laptop.

If you only want to run it, go to [SETUP](SETUP.md). If you want to change it, go to [MAKE-YOUR-OWN](MAKE-YOUR-OWN.md).

**Contents:** [1 Story](#1-a-reason-to-fight) · [2 Rhythm](#2-a-rhythm) · [3 Storyboard](#3-still-pictures-first) · [4 Bodies](#4-two-bodies-from-soft-balls) · [5 Anime look](#5-the-anime-look) · [6 Movement](#6-weight) · [7 Faces](#7-faces) · [8 Fire](#8-fire-that-remembers) · [9 Canyon](#9-the-canyon) · [10 Stones](#10-the-stack) · [11 A shot](#11-how-one-shot-is-written) · [12 Render](#12-the-long-render) · [13 Sound](#13-sound) · [14 Checks](#14-checks) · [15 Mistakes](#15-what-went-wrong)

---

## 1. A reason to fight
Most short fights have none. This one started with a sentence: **it broke something small.**

Someone calm is stacking stones in a storm. A dragon lands and the stack falls. That is enough. You know who is angry and why, without a word. It also gives the ending for free: put the stone back.

The two are built as opposites, so you can tell them apart even in a black shape:

| | The dragon | The calm one |
|---|---|---|
| Shape | Wide, sharp, heavy | Thin, smooth, light |
| Moves | With its whole body | With one hand |
| Colour | Blue fire on black | Violet on pale silver |
| Feeling | Shows everything | Shows almost nothing |
| Side of the picture | Always left | Always right |

The last line matters most. They never swap sides, so you never get lost, even when a shot is 11 frames long.

## 2. A rhythm
Eight rules, decided before any 3D:

1. A normal shot lasts about one second. A few are much longer, so the fast ones feel fast.
2. Three big hits, near 20%, 50% and 87% of the film.
3. Every big hit freezes into black and white drawings: 6 frames, then 9, then 11. Each one is longer than the last.
4. Show both bodies clearly for about three frames right before they touch.
5. Cut wide straight after a big hit, so you see what it did.
6. After hit 2, a real rest: 60 frames where only the rain moves.
7. One colour each, never swapped.
8. End on what it cost, not on a winner.

![The film on one line](assets/timeline.svg)

## 3. Still pictures first
All 41 shots were made as still pictures in real 3D before anything moved. For each one: where is the camera, what happens before the hit, the hit, after the hit, and **why is this cut here**. If a shot had no answer to the last question, it went out.

You can read all of them in [STORYBOARD](STORYBOARD.md).

This is the cheapest place to be wrong. Changing a still takes a minute. Changing a finished shot means moving it, rendering it and fixing its sound again.

## 4. Two bodies from soft balls
Files: [`lib.py`](../film/src/lib.py), [`fighter_a.py`](../film/src/fighter_a.py), [`fighter_b.py`](../film/src/fighter_b.py)

Nobody pushed clay around with a mouse. A body is a list of simple shapes: cones, balls and boxes. Each has a place, a size and the name of a bone.

```python
s = Sculpt()
s.cone((0,0,1.2), (0,0,1.6), .30, .38, "chest")      # from here to there, thick to thicker
s.ell((0,-.2,1.5), (.3,.2,.25), "chest", k=.08)      # an egg shape. k says how softly it melts in
```

1. **Melt.** The shapes are blended into one soft volume, so there is no seam between shoulder and arm.
2. **Skin.** The volume becomes a clean mesh of four-sided faces.
3. **Bones.** Every point asks which shapes are close to it and follows their bones. That is why no weights were painted by hand.
4. **Zones.** Belly, mouth, wing skin and glowing cracks are numbers stored on the points, which the material reads.
5. **Ink.** A second, slightly bigger copy of the body is turned inside out and painted black. That is the outline.

| | The dragon | The calm one |
|---|---|---|
| Parts | 73 | 35 |
| Polygons | 224,428 | 186,674 |
| Bones | 51 | 53 |

## 5. The anime look
File: [`mats.py`](../film/src/mats.py)

A normal cel shader takes all the light on a surface, adds it up, and cuts the sum into two or three flat bands. With one light that looks great. With blue fire, violet power and a grey sky at once, the sum is mud.

Here **every light is measured alone and cut alone**:

```
light 1 (blue fire)     how much?  ->  cut into a hard band  ->  paint it blue
light 2 (violet power)  how much?  ->  cut into a hard band  ->  paint it violet
light 3 (grey sky)      how much?  ->  cut into a hard band  ->  paint it grey
                                                      then lay them over the base colour
```

![One grey, one blue and one violet light on three test monkeys](assets/shader.jpg)

So a violet edge stays a clean violet edge, even next to fire. Blender 5.3 has the two nodes for it: **Light Evaluation** inside **Light Accumulation**.

Two things to know if you copy it:
- The older way, Shader to RGB, gives plain black when used together with Light Accumulation.
- Use the **Standard** view. AgX, the default, softens strong colours, and the violet was no longer our violet.

## 6. Weight
File: [`life.py`](../film/src/life.py)

The first moving test looked like toys on strings. The poses were right and the bodies had no weight.

What fixed it: **I pose only the big things, and the rest is dragged along.** Tail, wing fingers, crest, claws and toes hang on small springs. They are worked out 240 times per film second, starting before the shot begins, so in the first frame they are already moving. When the dragon stops, its tail does not. It arrives late, goes too far and comes back.

Other small things that make a body feel heavy:
- The chest breathes all the time, even in a fight.
- When it looks at something, the neck turns a little and the head turns the rest.
- Feet are pinned to the ground and the legs bend to reach them.
- A wing folds on the way up and opens on the way down.
- The camera is held by a hand: slow drift, tiny shake, and a jolt when something lands.

## 7. Faces
File: [`face.py`](../film/src/face.py)

Eyelids, brows, nose, lips and pupils are extra sliders, laid over the finished models when the film runs. A face is a few numbers:

```python
glare = dict(lid=.42, low=.34, slant=1.05, brow=.85, pup=.55, snarl=.28)
```

The dragon uses all of it. The calm one is kept nearly still, so when its face does move, you notice.

## 8. Fire that remembers
File: [`air.py`](../film/src/air.py)

A flame is a line of points. Each point left the mouth a moment ago and was carried by the wind and by the way the head was moving **at that moment**. So when the dragon turns its head, the fire bends behind it. No fluid simulation, and it is quick to compute.

The price: a flame needs its past. **Never start a render in the middle of a shot**, or its first frames have short, wrong fire. `studio.py` takes care of this.

## 9. The canyon
File: [`canyon.py`](../film/src/canyon.py)

The first canyon was grey blocks and the dark fighters vanished in it. The second one was built around them:
- Cliffs from layers and basalt columns, with photographed rock on top.
- A pale gap in the sky behind the fighters, in nearly every shot. A dark body needs a bright hole to stand in.
- A flooded floor, so every fire and every flash is there twice.
- Clouds lit from inside, mist between the layers, rain near, middle and far.
- Something always moves, even when both stand still.

## 10. The stack
File: [`bake_stack.py`](../film/src/bake_stack.py)

The falling stones are the only real simulation. Five rocks settle on each other with true gravity, then the ledge gets a kick. The result is saved in `film/sim/stack.json`, so they fall the same way every time.

## 11. How one shot is written
Files: `duel1.py` to `duel4.py`, with the shared tools in [`duel.py`](../film/src/duel.py)

A shot is a function. It gets the frame number and puts everything where it belongs for that frame. Nothing is stored in Blender's timeline.

```python
@shot("S01", 0, 35)                 # name, first frame, last frame
def s01():
    k = film.k                      # which frame of this shot
    ...                             # pose, faces, fire, stones
    cam(...)                        # where the camera is, what it looks at, the lens
    scene(...)                      # sky and the three lights
    out(...)                        # rain, wind, cliffs
```

Why code and not key frames? Because a change is one number and it is the same every time. When a hit felt late, the fix was a number, and only that shot had to be looked at again.

[`my_shot.py`](../film/src/my_shot.py) is a small complete example with a note on every line.

## 12. The long render
File: [`studio.py`](../studio.py)

| | Time | Notes |
|---|---|---|
| Build the scene from code | 17 s | 242 meshes, about 703,000 polygons |
| One full picture | about 1 min | most of it is starting up and warming the flames |
| Whole film, half size | 36 min | for checking movement |
| Whole film, 1080x1920 | 107 min | two Blenders at once |

Rules that came from pain:
- Every frame is its own PNG. If it stops, you lose one frame, not the film.
- Split the work only where a shot starts.
- One Blender should not make too many shots in a row. After many shots it closed without a message. Unused data is now cleared as it goes.
- Watch heat and disk space. The final reached 83 °C and its frames took 3.6 GB.

## 13. Sound
Folder: [`sound/`](../sound/README.md)

- The music was **written after the picture was cut**, so every bar starts on a cut or a hit. It is in E minor with a Japanese scale, and the small tune at the start is the stones.
- It is played by real recorded instruments: a free orchestra and hand drums.
- 52 cues, each with a start frame. A dragon's voice is alligator, panther and elephant recordings, slowed and layered.
- Before each big hit, everything drops by 6 dB for a moment.
- At the last hit there are 11 frames of nothing at all. Then the boom.
- Final loudness is -14 LUFS, what most apps play at.

## 14. Checks
Looking is not enough at 1,260 frames, so a script checked each one:
- All the right size, none of them black by accident, and no picture twice in a row outside the three frozen hits.
- The three hits sit on their exact frames, and the sound does too.
- The step from the last frame to the first is smaller than a normal step around it, so the loop has no jump.
- For this repo: the scene was built again from the code alone, 41 pictures were rendered, one from the start of each shot, and compared with the film. All 41 matched.

And then watch it on a phone, with sound, like everybody else will.

## 15. What went wrong
The useful part.

| What happened | What it taught me |
|---|---|
| The first movement had no weight | Pose the big things and let springs move the rest |
| Hits landed 4 to 6 frames before their boom | Your eye forgives one frame, not five. Picture and sound share one frame list now |
| Dark fighters on dark rock | Light the hole behind them before you light them |
| The violet looked wrong | It was the colour view, not the colour. Standard, not AgX |
| Fire was cut short in the first frames of a clip | Flames need their past. Start at the beginning of the shot |
| Pictures came out black after mixing two shader methods | Shader to RGB and Light Accumulation do not go together |
| Blender said "finished" and there was no picture | It ends with code 0 even when the script failed. Check that the file is there |
| Blender closed silently after many shots | Clear unused data, and give each worker fewer shots |
| The disk ran completely full once | Work out the space first: number of frames times the size of one |
| Renders took a third longer than I guessed | Measure a few frames from many different shots, then add a third |
