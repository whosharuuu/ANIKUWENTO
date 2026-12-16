"""Verify the portable V5 inputs and tools without creating frames or calling APIs."""
import os
from pathlib import Path
import shutil
import subprocess
import sys

import imageio_ffmpeg
import numpy as np
import PIL

ROOT = Path(__file__).resolve().parents[1]


def check_ffmpeg():
    exe = imageio_ffmpeg.get_ffmpeg_exe()
    print("FFmpeg", imageio_ffmpeg.get_ffmpeg_version(), exe)
    for flag, required in [
        ("-encoders", {"libx264", "aac"}),
        ("-decoders", {"h264", "aac"}),
        ("-filters", {"ass", "subtitles", "atempo"}),
    ]:
        listing = subprocess.check_output([exe, "-hide_banner", flag], text=True)
        names = {fields[1] for line in listing.splitlines()
                 if len(fields := line.split()) >= 2}
        missing = required - names
        if missing:
            raise SystemExit(f"FFmpeg {flag} missing {sorted(missing)}")
    if sys.platform.startswith("linux"):
        if not shutil.which("fc-match"):
            raise SystemExit("Install fontconfig and repeat the check.")
        subprocess.run(["fc-match", "sans"], check=True)


def main():
    os.chdir(ROOT)
    sys.path.insert(0, str(ROOT))
    print("Python", sys.version.split()[0], "Pillow", PIL.__version__, "NumPy", np.__version__)
    for source in Path("Sulat").rglob("*.py"):
        compile(source.read_bytes(), str(source), "exec")
    check_ffmpeg()
    subprocess.run([sys.executable, ".agents/skills/pinoy-v3/restore.py"], check=True)
    from Sulat import anikuwento_assets as assets
    assets.verify()
    captions = Path("Sulat/Sulat.ass").read_text(encoding="utf-8-sig")
    if "Dialogue:" not in captions or "PlayResY: 1920" not in captions:
        raise SystemExit("Missing V5 portrait caption data.")
    try:
        from Sulat.Rebisado import opening5 as clip
    finally:
        os.chdir(ROOT)
    if len(clip.amps) != 2700 or not np.isfinite(clip.amps).all() or len(clip.words) != 228:
        raise SystemExit("Unexpected V5 audio or word timings.")
    print("ANIKUWENTO V5 inputs OK (2700 frames, 228 words). No render performed.")


if __name__ == "__main__":
    main()
