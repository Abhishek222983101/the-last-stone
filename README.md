<div align="center">

<a href="https://x.com/abhishekislinux/status/2137933303508574518"><img src="docs/assets/banner.svg" alt="The Last Stone. A dragon and a calm figure face each other in the rain over a small stack of stones." width="100%"></a>

<br>

**A dragon knocks over someone's little stack of stones. They fight about it for 42 seconds.**<br>
Every bone, punch, flame and raindrop is Python running in Blender. No AI video, no motion capture, no bought models.

<br>

![length](https://img.shields.io/badge/film-42%20s%20%C2%B7%2041%20shots%20%C2%B7%201%2C260%20frames-7c3aed?style=flat-square)
![blender](https://img.shields.io/badge/Blender-5.3%20EEVEE-1e90d6?style=flat-square)
![code](https://img.shields.io/badge/code-4%2C500%20lines%20of%20Python-1e90d6?style=flat-square)
![scene](https://img.shields.io/badge/whole%20scene%20builds%20in-17%20s-0f7b4b?style=flat-square)
![machine](https://img.shields.io/badge/made%20on-one%20laptop-5f6068?style=flat-square)
![licence](https://img.shields.io/badge/code-MIT-5f6068?style=flat-square)
![art](https://img.shields.io/badge/fighters%20and%20film-CC%20BY--NC%204.0-5f6068?style=flat-square)

<br>

[**▶ Watch it**](https://x.com/abhishekislinux/status/2137933303508574518) &nbsp;·&nbsp;
[**🚀 Run it**](#run-it-yourself) &nbsp;·&nbsp;
[**🛠️ How it was made**](#how-it-was-made) &nbsp;·&nbsp;
[**🎨 Make your own**](#make-your-own) &nbsp;·&nbsp;
[**🎬 All 41 shots**](docs/STORYBOARD.md) &nbsp;·&nbsp;
[**🤖 For AI agents**](AGENTS.md)

<br>

<img src="docs/assets/hero.gif" alt="Blender on the left with the code and the grey 3D models moving, the finished frame on the right. Then the dragon is built up: bones, wireframe, skin weights, solid, finished." width="92%">

<sub><b>Left: the code and the real Blender window. Right: the finished frame.</b> Then the dragon, layer by layer.</sub>

</div>

<img src="docs/assets/divider.svg" width="100%" alt="">

## In 30 seconds

| | |
|---|---|
| **The story** | Someone calm sits in a storm, balancing a small stack of stones. A dragon lands and the stack falls. They fight. Nobody wins. At the end a huge claw gently puts the last stone back, and that picture is also the first frame, so the film never ends. |
| **What it is** | A 42 second vertical anime fight, 1080x1920 at 30 fps, with its own music and sound. |
| **What is different** | There is no animation file. The fighters, the canyon, the fire and all 41 shots are written as code. Run it and Blender builds everything from nothing. |
| **What you can do with it** | Render the film, look at any frame as bare 3D models, recolour the dragon, write your own shot with the same fighters, or take the anime shader into your own project. |

<div align="center">
<a href="https://x.com/abhishekislinux/status/2137933303508574518"><img src="docs/assets/watch.jpg" alt="Watch the full 42 second film with sound" width="72%"></a>
<br><sub><a href="https://x.com/abhishekislinux/status/2137933303508574518">The full film with sound, on X</a>. Prefer a file? <a href="media/the-last-stone-540p.mp4">Small version in this repo</a>.</sub>
</div>

## See it

<table>
<tr>
<td width="25%"><img src="docs/assets/stone.gif" alt="A pale stone floats down onto a stack"><br><sub><b>0 s. The last stone.</b> Nobody is touching it.</sub></td>
<td width="25%"><img src="docs/assets/challenge.gif" alt="A red eye opens and the dragon lands"><br><sub><b>3 s. The challenge.</b> The ledge breaks. So does the stack.</sub></td>
<td width="25%"><img src="docs/assets/grip.gif" alt="A hand closes and the dragon is dragged through a pillar"><br><sub><b>11 s. The grip.</b> One hand closes, a pillar pays for it.</sub></td>
<td width="25%"><img src="docs/assets/fire.gif" alt="Blue fire hits an open palm and splits"><br><sub><b>14 s. All of its fire.</b> Against one open hand.</sub></td>
</tr>
<tr>
<td width="25%"><img src="docs/assets/rest.gif" alt="The dragon lies in the river in the rain"><br><sub><b>23 s. Only rain.</b> The stone lies between them.</sub></td>
<td width="25%"><img src="docs/assets/ignition.gif" alt="The dragon gets up and catches fire"><br><sub><b>32 s. It gets up.</b> Everything it has left, at once.</sub></td>
<td width="25%"><img src="docs/assets/clash.gif" alt="Claw meets palm, black and white frames, then an explosion"><br><sub><b>36 s. Claw meets palm.</b> Black, white, silence, boom.</sub></td>
<td width="25%"><img src="docs/assets/ending.gif" alt="The claw puts the last stone back"><br><sub><b>40 s. The apology.</b> And the film starts again.</sub></td>
</tr>
</table>

### The whole film on one line

<img src="docs/assets/timeline.svg" alt="All 41 shots on one line with the loudness of the sound below. Three hits at 8.5, 21 and 36.6 seconds, two seconds of only rain at 23 seconds, and full silence before the last boom." width="100%">

The line moves at the film's real speed. Look at hit 3: the sound drops to **zero** for 11 frames, then the boom arrives late. The quiet is what makes it loud.

<img src="docs/assets/divider.svg" width="100%" alt="">

## Run it yourself

You need three free things: **[Blender 5.3](https://www.blender.org/download/)** (or newer), **[ffmpeg](https://ffmpeg.org/download.html)** and **Python 3.9 or newer**. Nothing to `pip install`.

```bash
git clone https://github.com/Abhishek222983101/the-last-stone
cd the-last-stone
python studio.py check         # tells you what is missing, if anything
python studio.py still 1020    # your first picture
```

The first run builds the canyon and both fighters from code (17 seconds on my laptop). Then it makes frame 1020, the two of them at full power. If you see that picture in `renders/`, everything works.

| Command | What you get | On my laptop |
|---|---|---|
| `python studio.py still 1020` | One finished picture, full size | about 1 min |
| `python studio.py still 1020 --look clay` | The same picture as grey 3D models. Also `--look wire` | under 1 min |
| `python studio.py shots` | The list of all 41 shots | instant |
| `python studio.py shot S32` | One shot as a small video with its sound | a few minutes |
| `python studio.py mine` | Your own shot, from `film/src/my_shot.py` | a few minutes |
| `python studio.py preview --workers 2` | The whole film at half size | about 36 min |
| `python studio.py final --workers 2` | The whole film at 1080x1920 | 1 h 47 min |

*My laptop: Acer Nitro, RTX 5050 with 8 GB, Linux. `--workers 2` runs two Blenders at once and needs about 8 GB of graphics memory. Leave it out if you have less.*

**You can stop at any time.** Press Ctrl+C, run the same command later, and it goes on where it was.

> **Before a long render:** close your browser, plug in the charger and set the fans high. The final kept my graphics card at up to 83 °C.

Blender not found, black pictures, or something else? See **[the setup guide](docs/SETUP.md)**. It has steps for Windows, Mac and Linux, and a table of problems with their fixes. I have only tested this on Linux, so if you try it on Windows or Mac, please open an issue and say how it went.

<img src="docs/assets/divider.svg" width="100%" alt="">

## How it was made

Three days, one laptop. This is the short version. The long one, with the reasons and the mistakes, is **[HOW-IT-WAS-MADE.md](docs/HOW-IT-WAS-MADE.md)**.

<div align="center"><img src="docs/assets/layers.gif" alt="The same frame as wireframe, then grey clay, then finished" width="46%"><br><sub>Frame 1020, three times: wires, clay, finished.</sub></div>

**1. A reason to fight.** Before any 3D there was one sentence: *it broke something small.* A fight with a reason is easy to follow, even at 41 shots in 42 seconds.

**2. A rhythm.** Three big hits. Each one holds on black and white drawings for longer than the last: 6 frames, then 9, then 11. After the second hit, two seconds where only the rain moves.

**3. A storyboard with real 3D.** All 41 shots were posed, lit and framed as still pictures first. Nothing moved until the stills told the story alone.

**4. Bodies made from soft balls.** Each fighter is a list of balls and cones that melt into each other, turned into a clean mesh. Every ball knows which bone it belongs to, so the skin follows the skeleton without painting any weights by hand.

| | The dragon | The calm one |
|---|---|---|
| **Bones** | 51 | 53 |
| **Parts** | 73 | 35 |
| **Polygons** | 224,428 | 186,674 |
| **Height** | 3 m at the brow | 2 m at the brow |
| **Its code** | [`fighter_a.py`](film/src/fighter_a.py) | [`fighter_b.py`](film/src/fighter_b.py) |

**5. An anime look that can take three lights.** Most cel shaders add all light together and then cut it into bands. This one cuts **each light on its own**, so blue fire, violet power and grey sky each paint their own clean edge on the same body. See [`mats.py`](film/src/mats.py).

<div align="center"><img src="docs/assets/shader.jpg" alt="The shader on three test monkeys: flat shadows, a thin blue edge on the left, a thin violet edge on the right" width="62%"><br><sub>The same shader on Blender's test monkey. One grey light, one blue, one violet. They never mix.</sub></div>

**6. Weight.** I only set the big poses. Tails, wings, crests, fingers and toes hang on small springs, worked out 240 times per film second, so they drag, whip and settle by themselves. See [`life.py`](film/src/life.py).

**7. Faces.** Real eyelids, brows, pupils and lips on top of the models. The dragon snarls. The calm one never shows much, and that is the point. See [`face.py`](film/src/face.py).

**8. A canyon that never stands still.** Basalt cliffs, a flooded river that mirrors the fight, clouds lit from inside, waterfalls, wind, and rain at three depths. See [`canyon.py`](film/src/canyon.py) and [`air.py`](film/src/air.py).

**9. Sound to the exact frame.** The music was written for this cut and is played by real recorded instruments. 52 sound cues sit on their frames. The only generated sound is the very low drop under the big hits. See [`sound/`](sound/README.md).

**10. Checks before trust.** Every one of the 1,260 frames was checked for size, black frames and repeats, and the join from the last frame to the first was measured so the loop does not jump.

<img src="docs/assets/divider.svg" width="100%" alt="">

## Make your own

**Change six colours, get a new dragon.** Same code, same pose, no other edits:

<div align="center"><img src="docs/assets/ember.jpg" alt="Left: the blue dragon from the film. Right: the same frame with an orange ember dragon." width="72%"></div>

**Write your own shot.** Open [`film/src/my_shot.py`](film/src/my_shot.py). It is a short, commented example where the two meet and the dragon roars. Change it and run `python studio.py mine`.

```python
@shot("MY01", 0, 44)
def my01():
    dragon(...)   # its pose at a few frames, its face, its fire
    calm(...)     # the same for the other one
    cam(...)      # where the camera stands, what it looks at, the lens
    scene(...)    # the gap of light in the sky and the three lights
    out(...)      # rain, wind and the light on the cliffs
```

**Borrow the fighters.** After the first run, open your own Blender file, choose File, Append, pick `film/canyon_duel.blend`, then Collection, `Fighter_A`. and what had to be thrown away and done again. with its bones and materials.

All recipes, step by step: **[MAKE-YOUR-OWN.md](docs/MAKE-YOUR-OWN.md)**. What each file does: **[CODE-MAP.md](docs/CODE-MAP.md)**.

## What is in here

```
the-last-stone/
├── studio.py          one command for everything
├── film/
│   ├── src/           the film: fighters, canyon, shader, movement, all 41 shots
│   ├── textures/      two photographed rocks and one sky (free, CC0)
│   ├── sim/           the falling stack, from a real gravity run
│   └── shots.json     the shot list
├── sound/             the score, the 52 cues and the mixer (recordings: Releases page)
├── media/             a small copy of the finished film
└── docs/              setup, how it was made, storyboard, recipes
```

## Honest notes

- **Who did what.** I directed it: story, look, rhythm, and what had to be thrown away and done again. The Python was written with [Claude Code](https://claude.com/claude-code), an AI coding agent. No AI image or video model made any picture in the film. Every frame is a normal Blender render, and this repo is the proof.
- **The code is dense.** It was written fast to make one film, not to be a library. The notes at the top of each file say what it does, and [CODE-MAP](docs/CODE-MAP.md) tells you where to look.
- **Small flaws I left in.** Some rain rings look slightly many-sided when the film stands still, and there are flat blue bands low in the picture around 37 seconds.
- **Not in this repo:** the full quality master, and 19 sound effects whose licence allows using them but not passing the files on. If you rebuild the sound, free ones take their place by themselves, so nothing is missing. See [the sound guide](sound/README.md).

## Licence

| What | Licence | In short |
|---|---|---|
| The tools and the engine | [MIT](LICENSE) | Do what you like, keep the notice |
| The two fighters, the 41 shots, the music, the film and its pictures | [CC BY-NC 4.0](LICENSE-ART.md) | Use and remix with credit, not for money |
| Textures and recordings by others | [CREDITS.md](CREDITS.md) | Free ones only, all named |

If you make something with this, tag [@abhishekislinux](https://x.com/abhishekislinux). I want to see it.

<img src="docs/assets/divider.svg" width="100%" alt="">

<div align="center"><sub>It broke something small. Then it put it back.</sub></div>
