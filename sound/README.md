# Sound

The music and every effect in the film, placed to the frame. The finished sound is already inside `media/the-last-stone-540p.mp4`, and `studio.py` uses that one. **You only need this folder if you want to change the sound.**

## What is here

| File | What it does |
|---|---|
| `score.py` | The music, written note by note |
| `cues.json` | The 52 sound cues: name, first frame, last frame, loudness |
| `finish_audio.py` | Builds the effects, mixes everything, sets the loudness |
| `sampler.py` | Plays the recorded instruments |
| `standin.py` | Free replacements for 19 sounds that may not be shared |
| `map.json` | The true pitch, start and loudness of each orchestra recording |
| `tune.py` | Makes `map.json`, only needed for new instruments |

## Build it

1. Download `sounds-cc0.zip` (about 390 MB) from the [Releases page](https://github.com/Abhishek222983101/the-last-stone/releases) and unpack it **into this folder**. You get `orchestra/`, `taiko/` and `film/`.
2. Then:
   ```
   pip install numpy scipy soundfile
   python sound/finish_audio.py
   ```
3. After about 25 seconds you have `sound/mix/full_mix.wav`, plus the music and the effects alone.

You will see `free stand-in for ...` 19 times. That is normal and the mix is complete, see below.

## Why 19 sounds are replaced
19 whooshes, rain and stone hits in the film come from the [Sonniss GDC Game Audio Bundle](https://sonniss.com/gameaudiogdc/). Their [licence](https://sonniss.com/gdc-bundle-license/) lets anyone use them in a film, but not pass the files on. So they are not here.

`standin.py` builds a free replacement for each one, with its hits at the same moments. Measured against the film, the loudness is typically within 0.3 dB, and the silence and the last boom are the same. It is not the exact same rain, but nothing is missing.

Want the exact film sound? Get these from Sonniss (free), convert them to FLAC and put them into `sound/pro/`. They are used automatically.

<details><summary>The 19 file names</summary>

```
Action_Swirl_Whoosh_HW_04.flac
Action_Swish_HW_02.flac
Drop_Rock_On_Rock_Debris_RBD_03.flac
EFX_SD_Sliding_Whoosh_By_06.flac
EFX_SD_Sliding_Whoosh_By_15.flac
EFX_SD_Sliding_Whoosh_By_34.flac
Fast_Action_Swish_HW_05.flac
HandDrum_Reverse_SlowDown_Fienup_003.flac
Heavy_Sci_Fi_Hit_HW_09.flac
Hit_Rock_Debris_RBD_02.flac
Rain_Heavy_Fienup_005.flac
Scree_Rock_RBD_06.flac
Seq_2_1_Hit_3_96_HK1.flac
Smash_Rock_On_Debris_RBD_04.flac
Storm_Far.flac
Storm_Medium.flac
Swirl_Whoosh_HW_42.flac
Thunder_Boom_Fienup_005.flac
Thunder_Crack_Fienup_016.flac
```

`Storm_Far` is cut from "Rain Thunder So Far_MB 06" and `Storm_Medium` from "Rain_Medium_Fienup_008".
</details>

## Change something

| I want | Do this |
|---|---|
| Move a sound | Change `a` (first frame) in `cues.json`. 30 frames are one second |
| Another tune | `MOT` near the top of `score.py`: pairs of frame and note. 76 is E5 |
| Only the music | Take `mix/music_only.wav` |
| Use my mix in the video | `ffmpeg -i renders/the-last-stone_final.mp4 -i sound/mix/full_mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k mine.mp4` |

## Where the free ones come from
All CC0, so you may do anything with them: [VSCO 2 Community Edition](https://github.com/sgossner/VSCO-2-CE) (orchestra), [FreePats World Percussion](https://freepats.zenvoid.org/Percussion/world-and-rare-percussion.html) (drums), and the [USC and Sunset Editorial libraries](https://archive.org/details/sound-effect-libraries-red-gold-sunset-editorial) (41 film effects). `used_music.json` and `used_effects.json` list each file.
