# For AI coding agents

A 42 s anime film (1,260 frames, 30 fps, 1080x1920) made entirely by Python in Blender 5.3. No keyframes are stored: every frame is computed from its number.

## Start
1. `python studio.py check`, then `python studio.py still 1020 --size .5 --samples 8` as a smoke test.
2. Read `docs/CODE-MAP.md` before opening files in `film/src`. Lines are long and dense: search first, then read a small range.

## Rules that save hours
- **Never render from the middle of a shot.** Flames and trails remember the frames before them. `studio.py` handles this. If you call `duel.py` yourself, start at the shot's first frame (`film/shots.json`).
- **Test small.** Use `--size .3 --samples 4`. Most of the time goes into building each frame, so a tiny picture still takes one to three seconds.
- **Never run more than two Blenders at once** on 8 GB of graphics memory.
- Changes in `fighter_a.py`, `fighter_b.py`, `mats.py`, `world.py`, `real.py`, `paint.py` or `lib.py` need `python studio.py build` first. Everything else is read fresh on each run.
- Blender ends with code 0 even when the script failed. Check that the picture exists and read the log in `renders/`.
- Keep the colour view on **Standard**. AgX changes the violet and the blue.
- Shader to RGB gives black together with Light Accumulation in 5.3. Use the Light Evaluation node, as `mats.py` does.
- The dragon is always on the left, the calm one on the right. Shots marked `flip=1` are mirrored after the render, so their code is written the other way round.
- Look at every picture you make before you say it works.

## Words used in the code
`A` dragon, `B` calm one, `film.k` frame inside the shot, `film.F` frame in the film, `WZ` height of the water, `ez(a,b,k)` a soft 0 to 1 between two frames, `V(x,y,z)` a vector.
