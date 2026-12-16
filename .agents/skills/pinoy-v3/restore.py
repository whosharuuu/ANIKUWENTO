"""Restore the original reference videos from tracked parts, without re-encoding."""
import argparse
from hashlib import sha256
from pathlib import Path

REF = Path(__file__).resolve().parent / "references"
VIDEOS = {
    "Pepe-Reels.mp4": (11, 7378331, "ac65481a253aeac78e87affb0b06f347ad70978dcce1b1bec28feb5c902d958a"),
    "Nico-V3.mp4": (7, 4952458, "5697a2a8e19bf3fcd521eafc9d9ef05b81b855eb0eb4597e32718d1bb89f3b2d"),
}


def restore(name):
    count, size, expected = VIDEOS[name]
    target = REF / name
    if target.exists():
        if sha256(target.read_bytes()).hexdigest() != expected:
            raise SystemExit(f"Existing {name} differs. Move it aside before restoring.")
    else:
        data = b"".join(
            (REF / "parts" / f"{name}.{index:03d}").read_bytes()
            for index in range(1, count + 1)
        )
        if len(data) != size or sha256(data).hexdigest() != expected:
            raise SystemExit(f"Invalid parts for {name}. Check the repository checkout.")
        with target.open("xb") as output:
            output.write(data)
        if sha256(target.read_bytes()).hexdigest() != expected:
            raise SystemExit(f"Verification failed for {name}.")
    print(f"Verified {name} ({size} bytes, SHA-256 {expected})")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--include-archive", action="store_true",
                        help="Also restore Nico-V3.mp4 for archival access only")
    args = parser.parse_args()
    restore("Pepe-Reels.mp4")
    if args.include_archive:
        restore("Nico-V3.mp4")
