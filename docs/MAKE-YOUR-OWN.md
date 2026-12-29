# Make your own

Easiest first. Try each one small before you render it large.

## 1. Look inside any frame
```
python studio.py still 967 --look wire
python studio.py still 967 --look clay
python studio.py still 967
```
Same camera, same pose, three stages. Good for learning how a shot is built.

## 2. Change the colours
All colours of the fighters are in one place, `PAL` near the top of [`film/src/mats.py`](../film/src/mats.py). These six turn the blue dragon into the orange one in the README:

| Name | Film | Ember | What it colours |
|---|---|---|---|
| `a_tip` | `2EA8F2` | `FF7A2E` | Horn and claw tips |
| `a_vein` | `2EA8F2` | `FF7A2E` | Cracks in the skin and wings |
| `fl_out` | `19A8FF` | `FF5A19` | Outer flame |
| `fl_mid` | `5FD8FF` | `FFA63F` | Middle of the flame |
| `fl_core` | `E0F8FF` | `FFF3D6` | Heart of the flame |
| `L_blue` | `2EA8F2` | `FF7A2E` | The light it throws |

Then build the scene again, because colours are saved in it:
```
python studio.py build
python studio.py still 967 --size .5
```
Some shots add their own blue on top (glows and splashes in `duel1.py` to `duel4.py`). Search for the colour there if you want all of the film in orange. For the other fighter, change the names that start with `b_`.

## 3. Write your own shot
Open [`film/src/my_shot.py`](../film/src/my_shot.py), change something, then:
```
python studio.py mine --size .3 --samples 4     # quick look
python studio.py mine                           # half size
python studio.py mine --size 1 --samples 48     # full quality
```
If there is a mistake in your code, the command shows it.

Things to try:

| Change | How |
|---|---|
| Lens and camera | `cam((x,y,z),(x,y,z),30)`: where it stands, what it looks at, lens in mm. 20 is wide, 80 is a close portrait |
| A tilt | Add `roll=-8` to `cam` |
| Longer shot | Change `44` in `@shot("MY01",0,44)`, then move your key frames |
| Another pose | Swap `"stand"` for `"strike"` and others. All poses are in `Apose` and `Bpose` in [`shots.py`](../film/src/shots.py) |
| Another face | `"glare"`, `"roar"`, `"calm"` and more. All faces are in `X_` in [`face.py`](../film/src/face.py). Between two frames use `[(0,FA("glare")),(20,FA("roar"))]` |
| A jolt when something lands | `@shot("MY01",0,44,shake=[(20,.04,10)])`: frame, strength, how long it lasts |
| Violet power in a hand | `power(...)` in [`duel.py`](../film/src/duel.py) |
| Several shots | Add more `@shot` functions with frames that follow each other |

Directions: x goes right, y goes away from the camera, z goes up. The water is at height `WZ`. The dragon is about 3 m tall.

For a second film, copy the file to `my_film.py` and run `python studio.py mine my_film`.

## 4. Change a shot of the film
Find it with `python studio.py shots`, then search for `@shot("S32"` in `film/src`. Change it and look at only that shot:
```
python studio.py shot S32
```
Pictures already in `renders/` are kept, so delete that shot's folder first to see your change.

## 5. Use the fighters in your own Blender file
After the first run there is a normal Blender scene at `film/canyon_duel.blend`. In your own file: **File, Append**, choose that scene, open **Collection**, pick `Fighter_A` or `Fighter_B`. Take `Fighter_A_FX` too if you want its fire. You get the mesh, the bones and the materials.

Three things to know:
- Set **Render Properties, Color Management, View Transform** to **Standard**. The colours were picked for it.
- The faces and the moving fire are added by code on every frame. The appended model has its sculpted face and still flames.
- The fighters are free for non-commercial work with credit. See [LICENSE-ART.md](../LICENSE-ART.md).

## 6. Take only the anime shader
![Three test monkeys with flat shadows and thin blue and violet edges](assets/shader.jpg)

This picture is made by [`shader_demo.py`](../film/src/shader_demo.py), a small file you can copy from:
```
blender -b --factory-startup -P film/src/shader_demo.py
```
Leave out `-b` to open it in Blender and move the lights around.

[`mats.py`](../film/src/mats.py) works alone. Inside Blender:
```python
import sys; sys.path.insert(0, "/path/to/the-last-stone/film/src")
import mats
M = mats.get()                                  # all materials, by name: print(sorted(M))
d = bpy.context.object.data
d.materials.clear()                             # Blender's own grey material goes first
d.materials.append(M["b_blade"])
```
It needs EEVEE, the Standard view and lights. A grey or white light paints the lit side. A coloured light only cuts an edge, so use at least one of each. Sun lights are the easiest to start with. `b_skin` looks flat on other models, because it reads zones that only the calm one has. How it works is explained in [HOW-IT-WAS-MADE](HOW-IT-WAS-MADE.md#5-the-anime-look).

## 7. New music or new sounds
See [sound/README.md](../sound/README.md).
