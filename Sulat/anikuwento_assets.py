"""Resolve the same episode assets on Windows and in a clean cloud checkout."""
import hashlib
import os
from pathlib import Path
import shutil
import subprocess

ASSETS = Path(__file__).resolve().parents[1] / "assets"
FONTS = ASSETS / "fonts"
MUSIC = ASSETS / "music"
TRACK = MUSIC / "Panaginip.mp3"
TRACK_HASH = "2b3d2c81ef85131b1444dfe54ee95deb7e98f9277054f153e13efe01ffb8ccd4"
PART_COUNT = 7
FONT_HASHES = {
    "Gelasio-Italic.ttf": "52559e845a4d33514e5f93bb9ae7dbeae1894a53f2c565a15f18af40cd337c09",
    "Kalam-Regular.ttf": "57cecb63d4608019371954274ae1d8c397764debd5b19d4a33c1efa4dc923c0b",
    "LiberationSans-Bold.ttf": "788abee4c806d660e8aee46689dd8540cd4bb98da03dcc9d171ce3efd99a9173",
    "LiberationSans-Regular.ttf": "76d04c18ea243f426b7de1f3ad208e927008f961dc5945e5aad352d0dfde8ee8",
}
SUBSTITUTES = {
    "arialbd.ttf": "LiberationSans-Bold.ttf",
    "segoeuib.ttf": "LiberationSans-Bold.ttf",
    "seguibl.ttf": "LiberationSans-Bold.ttf",
    "segoeui.ttf": "LiberationSans-Regular.ttf",
    "LHANDW.TTF": "Kalam-Regular.ttf",
    "georgiai.ttf": "Gelasio-Italic.ttf",
}


def music_path():
    """Return the verified original MP3, restoring only if absent."""
    if not TRACK.exists():
        data = b"".join(
            (MUSIC / "parts" / f"{TRACK.name}.{i:03d}").read_bytes()
            for i in range(1, PART_COUNT + 1)
        )
        if hashlib.sha256(data).hexdigest() != TRACK_HASH:
            raise ValueError("Panaginip parts are incomplete or corrupt.")
        with TRACK.open("xb") as output:
            output.write(data)
    if hashlib.sha256(TRACK.read_bytes()).hexdigest() != TRACK_HASH:
        raise ValueError(f"Unexpected file at {TRACK}. It was left unchanged.")
    return TRACK


def bundled_only():
    return os.environ.get("ANIKUWENTO_BUNDLED_FONTS") == "1"


def font_path(name):
    """Use the original typeface where installed, otherwise the bundled OFL font."""
    if not bundled_only() and os.name == "nt":
        native = Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts" / name
        if native.is_file():
            return str(native)
    return str(FONTS / SUBSTITUTES[name])


def has_arial_bold():
    if bundled_only():
        return False
    if os.name == "nt":
        return Path(font_path("arialbd.ttf")).name.lower() == "arialbd.ttf"
    if not shutil.which("fc-match"):
        return False
    family = subprocess.check_output(
        ["fc-match", "-f", "%{family}|%{style}", "Arial:style=Bold"], text=True
    ).lower().split("|")
    return len(family) == 2 and "arial" in family[0].split(",") and "bold" in family[1]


def caption_filter(relative_ass):
    """Call with the episode's existing relative ASS path and working directory."""
    if has_arial_bold():
        return f"ass={relative_ass}"
    directory = Path(os.path.relpath(FONTS)).as_posix()
    return (f"subtitles={relative_ass}:fontsdir={directory}"
            ":force_style='FontName=Liberation Sans'")


def verify():
    from PIL import ImageFont
    print("Verified music", music_path().name, TRACK_HASH)
    for name, digest in FONT_HASHES.items():
        path = FONTS / name
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError(f"Unexpected font file {name}")
        print("Verified font", name, ImageFont.truetype(str(path), 73).getname())
    print("Caption font", "Arial Bold" if has_arial_bold() else "Liberation Sans Bold")


if __name__ == "__main__":
    verify()
