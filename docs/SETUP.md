# Setup

You need Blender 5.3 or newer, ffmpeg and Python 3.9 or newer. A graphics card with 4 GB should do for single pictures. The film was made on 8 GB.

## Windows
1. Install Blender from [blender.org](https://www.blender.org/download/). The normal installer puts it where `studio.py` looks.
2. Open a terminal and run `winget install Gyan.FFmpeg` and `winget install Python.Python.3.13`. Close the terminal and open a new one.
3. ```
   git clone https://github.com/Abhishek222983101/the-last-stone
   cd the-last-stone
   python studio.py check
   ```

## Mac
1. Install Blender from [blender.org](https://www.blender.org/download/) into Applications.
2. With [Homebrew](https://brew.sh): `brew install ffmpeg python`
3. ```
   git clone https://github.com/Abhishek222983101/the-last-stone
   cd the-last-stone
   python3 studio.py check
   ```

## Linux
1. Get Blender 5.3 from [blender.org](https://www.blender.org/download/). Many systems ship an older one. Unpack it anywhere.
2. Install ffmpeg with your package manager.
3. ```
   git clone https://github.com/Abhishek222983101/the-last-stone
   cd the-last-stone
   BLENDER=/path/to/blender-5.3/blender python3 studio.py check
   ```

## First picture
```
python studio.py still 1020
```
Open `renders/final_1020.png`. You should see the dragon in blue fire on the left and the calm one in violet on the right, like the cover in the README.

## If something goes wrong

| You see | Do this |
|---|---|
| `Blender was not found` | Tell it where Blender is. Linux and Mac: `BLENDER=/path/to/blender python studio.py check`. Windows: `set BLENDER=C:\path\to\blender.exe`, then run it again. On a Mac the path ends in `Blender.app/Contents/MacOS/Blender` |
| `needs Blender 5.3 or newer` | An older Blender was found first. Install 5.3 and set `BLENDER` as above |
| `No picture came out` | Open the log file it names. The last lines say why |
| Blender closes by itself | Usually too little graphics memory. Close other programs, leave out `--workers 2`, or add `--size .5` |
| It is very slow | Check that Blender uses your graphics card, not the processor. On a laptop with two cards, choose the fast one in the system settings |
| `holds pictures made with other settings` | You changed the size or the samples. Move or delete that folder in `renders/` first. This stops two versions from being mixed in one video |
| `pictures are missing` | Run the same command again. It only makes what is missing |
| The computer gets hot | Set the fans high, do not block the vents, and use one worker |
| You changed a fighter and nothing happened | The bodies and materials are saved in the scene. Run `python studio.py build` once |

## Disk space
The repo needs about 100 MB. A preview needs about 1 GB, the final about 4 GB. When you have your video you can delete everything in `renders/`.

## Tested on
Linux, Blender 5.3.1, Python 3.14, RTX 5050 laptop. Windows and Mac are **not tested yet**. If you try one, please open an issue and tell me what happened, good or bad.
