# Code map

About 4,500 lines. The lines are long and dense, because it was written to make one film. Start with the notes at the top of a file, then search for the function you need.

## Where do I look if I want to...

| I want to change | Open |
|---|---|
| A colour | `mats.py`, the list `PAL` |
| How the shading works | `mats.py`, `cel()` |
| The dragon's body | `fighter_a.py` |
| The calm one's body | `fighter_b.py` |
| A pose | `shots.py`, `Apose` and `Bpose` |
| A face | `face.py`, the list `X_` |
| How heavy or loose something moves | `life.py`, the springs near the top |
| Fire and smoke | `air.py` |
| Cliffs, water, sky, bloom | `canyon.py` |
| What happens in a shot | `duel1.py` to `duel4.py`, search for `@shot("S16"` |
| Hits, dust, splashes, needles | `duel.py` |
| When a sound plays | `../../sound/cues.json` |

## The road from code to picture

```
build_scene.py ──> canyon_duel.blend          once, 17 s
   fighter_a, fighter_b, mats, world, real, paint, shots, lib

duel.py ──> one picture per frame             every time
   1. which shot is this frame in?            duel1 to duel4
   2. pose + springs                          life
   3. face                                    face
   4. fire, smoke, eyes, weather              air
   5. cliffs, water, sky, rain                canyon
   6. camera, lights, render, mirror if asked film, duel

studio.py ──> a video                         joins pictures and sound
```

The scene file is only the stage and the two bodies. All movement comes from the code, so opening it in Blender shows them standing still.

## Files in `film/src`

| File | Lines | What it does |
|---|---|---|
| `build_scene.py` | 13 | Builds the stage and the bodies, then saves the scene |
| `lib.py` | 161 | Turns soft shapes into a mesh, makes bones, outlines, flames, poses |
| `fighter_a.py` | 183 | The dragon |
| `fighter_b.py` | 122 | The calm one |
| `mats.py` | 125 | The anime materials and all colours |
| `world.py`, `real.py`, `paint.py` | 247 | Earlier stages of the canyon. Rocks and sky from them are still used |
| `canyon.py` | 269 | The canyon you see in the film |
| `life.py` | 145 | Springs, wing beats, hand-held camera |
| `face.py` | 178 | Moving faces |
| `air.py` | 131 | Fire, smoke, eye glow, lightning, waterfalls |
| `duel.py` | 370 | Tools all shots share: hits, dust, power, water, cairn, render loop |
| `duel1.py` | 176 | Shots 1 to 13 |
| `duel2.py` | 238 | Shots 14 to 25 |
| `duel3.py` | 202 | Shots 26 to 37 |
| `duel4.py` | 176 | Shots 38 to 41 |
| `film.py` | 239 | Frame clock, shake, rain, light helpers |
| `board.py`, `film_shots.py`, `shots.py`, `shoot.py`, `test1.py` | 686 | From the storyboard and the first tests. The film still borrows poses and small tools from them |
| `bake_stack.py` | 28 | The gravity run for the falling stones |
| `look.py` | 47 | Finished, clay and wire pictures |
| `mine.py`, `my_shot.py` | 26 | Your own shot |
| `shader_demo.py` | 21 | The shader alone, on a test monkey |

## Settings
`studio.py` sets these for you. If you call Blender yourself:

| Name | Example | Meaning |
|---|---|---|
| `FR` | `958-986` or `10,20` | Which frames |
| `SCALE` | `.5` | Size, 1 is 1080x1920 |
| `SPP` | `48` | Samples per pixel |
| `OUTF` | `renders/test` | Folder for the pictures |
