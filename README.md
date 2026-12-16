# ANIKUWENTO

**Ang Sulat ng Patay** is a Filipino animated short. The current cut is [V5](Ang%20Sulat%20ng%20Patay%20-%20V5.mp4). Read [AGENTS.md](AGENTS.md) for creative direction and approval steps.

## Start a cloud session

Use Python 3.12. From the repository root, run the following commands in the environment setup or in a project virtual environment.

```sh
python -m pip install -r requirements.txt
python .agents/skills/pinoy-v3/restore.py
python -m compileall -q Sulat
python -c "from Sulat.Rebisado import opening5 as clip; assert len(clip.amps) == 2700 and clip.words; print('V5 data OK')"
```

The import check reads the timing data without rendering or contacting any service. No API key is required. Use a branch for changes and push the branch before switching to a fresh cloud task.

## Edit the episode

| File | Purpose |
| --- | --- |
| [Story](Sulat/story.txt) and [timeline](Sulat-Timeline-V4.jpg) | Script and visual plan |
| `Sulat/words.json`, `amp.npy`, `Sulat.ass` | Word timings, amplitude samples and highlighted subtitles |
| `Sulat/Rebisado/rig.py`, `village.py` | Drawing primitives and sets |
| `Sulat/Rebisado/episode.py` | Base episode. Its render command overwrites `final.mp4` and reads the audio from the V3 video in the project root. |
| `Sulat/Rebisado/opening5.py`, `assemble5.py` | V5 uses a new 109-frame opening plus the rest of `final.mp4` and its audio. |

The checked-in `Sulat/Rebisado/final.mp4` is the V4 base. Work in a disposable checkout for full renders. The comparison script expects the top-level V5 export to be absent, so use a separate destination when comparing a new cut.

## Rendering on Linux

The original scripts reference Windows fonts. For a preview, install Fontconfig and DejaVu fonts and run the following in a Linux shell at the repository root. It creates local font aliases in ignored directories. Substituted lettering and caption widths may differ from the Windows export.

```sh
set -e
for base in Sulat Sulat/Rebisado; do
    dir="$base/C:/Windows/Fonts"
    mkdir -p "$dir"
    for face in seguibl.ttf segoeuib.ttf segoeui.ttf georgiai.ttf LHANDW.TTF; do
        case "$face" in
            seguibl.ttf|segoeuib.ttf) family="DejaVu Sans:style=Bold" ;;
            segoeui.ttf) family="DejaVu Sans" ;;
            *) family="DejaVu Serif:style=Italic" ;;
        esac
        file=$(fc-match -f '%{file}' "$family")
        test -f "$file"
        if [ ! -e "$dir/$face" ]; then ln -s "$file" "$dir/$face"; fi
    done
done
```

After setup, `python Sulat/Rebisado/opening5.py` writes a preview sheet to `Sulat/Rebisado/v5test.jpg`. Check font layout before rendering. Full renders require FFmpeg with libass and H.264 support.

## Pinoy V3 skill

The [repository skill](.agents/skills/pinoy-v3/SKILL.md) includes the original character and animation source snapshots, storyboard layout and subtitle template. Its sole style reference is the final highlighted **Nay, Pahinga Muna**. The MP4 files are stored as lossless binary parts in `.agents/skills/pinoy-v3/references/parts/`. The setup command above joins the parts for Pepe-Reels.mp4 and checks SHA-256. It needs only Python and works offline. Repeating it verifies the existing copy. To retrieve the archival Nico test as well, add `--include-archive`. Keep that test and poses.jpg out of design decisions.

Use the source snapshots as examples. They depend on original episode inputs and Windows fonts. Run episode-specific code in a separate working directory and leave the references untouched.

## What stays local

The original music download, raw narration MP3, credentials, Windows fonts and temporary renders remain outside the repo. The processed narration, timing data, captions and mixes for this episode are included. Review new media and check for private data before committing.
