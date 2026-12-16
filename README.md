# ANIKUWENTO

**Ang Sulat ng Patay** is a Filipino animated short. The current cut is [V5](Ang%20Sulat%20ng%20Patay%20-%20V5.mp4). Read [AGENTS.md](AGENTS.md) for creative direction and approval steps.

## Start a cloud session

For a reusable private Codex Cloud environment, select only this repository. Use Python 3.12 with venv, pip and Linux Fontconfig. Run from the checkout root during setup.

```sh
bash scripts/setup_cloud.sh
```

This creates a project virtual environment, installs the dependencies and runs the [offline checks](scripts/check_cloud.py). If FFmpeg lacks a required feature, set `IMAGEIO_FFMPEG_EXE` to a compatible executable before repeating setup. No API key is needed. Leave the project private. Setup does not generate video, speech or previews.

In a fresh task with the prepared environment, activate the virtual environment and repeat the checks. These restore the reference and music from tracked parts, check the bundled fonts, check FFmpeg capabilities and load the V5 timing data. If the virtual environment is absent, repeat setup first.

```sh
source .venv/bin/activate
python scripts/check_cloud.py
```

Use a branch for changes and push the branch before switching to a fresh cloud task.

## Edit the episode

| File | Purpose |
| --- | --- |
| [Story](Sulat/story.txt) and [timeline](Sulat-Timeline-V4.jpg) | Script and visual plan |
| `Sulat/words.json`, `amp.npy`, `Sulat.ass` | Word timings, amplitude samples and highlighted subtitles |
| `Sulat/Rebisado/rig.py`, `village.py` | Drawing primitives and sets |
| `Sulat/Rebisado/episode.py` | Base episode. Its render command overwrites `final.mp4` and reads the audio from the V3 video in the project root. |
| `Sulat/Rebisado/opening5.py`, `assemble5.py` | V5 uses a new 109-frame opening plus the rest of `final.mp4` and its audio. |

The checked-in `Sulat/Rebisado/final.mp4` is the V4 base. Work in a disposable checkout for full renders. The comparison script expects the top-level V5 export to be absent, so use a separate destination when comparing a new cut.

## Music and typography

The [asset check](Sulat/anikuwento_assets.py) restores and verifies the full, original **Panaginip** MP3 in `assets/music/` from seven binary parts. It works offline and leaves any conflicting file untouched. The restored copy is ignored by Git. Both `sound2.py` and `sound3.py` use it automatically when run from `Sulat/`. Keep the song private. This migration does not grant publication rights.

For the approved 90-second mix, see [sound3.py](Sulat/sound3.py). It starts at the intro, follows Pepe's narration, lifts the music for the last letter and fades over the final two seconds. The timing and automation in that script are specific to this episode. For a new episode, adapt them to its actual recording and duration.

The [bundled fonts](assets/fonts/) work without the Windows font folder. On Windows the scripts prefer installed originals. ASS captions prefer Arial Bold when available and otherwise explicitly select Liberation Sans Bold at render time. The ASS file stays unchanged. Set `ANIKUWENTO_BUNDLED_FONTS=1` for portable typography even on Windows. Check lettering and caption wrapping before export.

Use FFmpeg with H.264, AAC, libass and the `ass` and `subtitles` filters. Install Fontconfig on Linux. The archival source snapshots in the skill are examples. When adapting them, use the current episode's font and caption helpers.

After setup, `python Sulat/Rebisado/opening5.py` writes a preview sheet to `Sulat/Rebisado/v5test.jpg`. Check font layout before rendering. Full renders require FFmpeg with libass and H.264 support.

## Pinoy V3 skill

The [repository skill](.agents/skills/pinoy-v3/SKILL.md) includes the original character and animation source snapshots, storyboard layout and subtitle template. Its sole style reference is the final highlighted **Nay, Pahinga Muna**. The MP4 files are stored as lossless binary parts in `.agents/skills/pinoy-v3/references/parts/`. The setup command above joins the parts for Pepe-Reels.mp4 and checks SHA-256. It needs only Python and works offline. Repeating it verifies the existing copy. To retrieve the archival Nico test as well, add `--include-archive`. Keep that test and poses.jpg out of design decisions.

Use the source snapshots as examples. They depend on original episode inputs and Windows fonts. Run episode-specific code in a separate working directory and leave the references untouched.

## What stays local

The raw narration MP3, credentials, proprietary Windows font files and temporary renders remain outside the repo. The processed narration, timing data, captions and mixes for this episode are included. Review new media and check for private data before committing.
