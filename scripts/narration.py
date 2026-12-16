"""ANIKUWENTO narration. No service calls without a subcommand."""
import argparse
import base64
import json
import math
import os
from pathlib import Path
import subprocess
import urllib.error
import urllib.request
import wave

import imageio_ffmpeg
import numpy as np

VOICE = "rtQi7gnMAQrJKwb841Tl"
MODEL = "eleven_v4"
ROOT = Path(__file__).resolve().parents[1]
API = "https://api.elevenlabs.io/v1/"
RATE = 24000


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def request(path, payload=None):
    key = os.environ.get("ELEVENLABS_API_KEY")
    if not key:
        raise SystemExit("Set ELEVENLABS_API_KEY as a Cloud HTTP secret for api.elevenlabs.io.")
    body = None if payload is None else json.dumps(payload).encode()
    req = urllib.request.Request(API + path, data=body, headers={
        "xi-api-key": key, "Content-Type": "application/json", "Accept": "application/json"})
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=180) as response:
            return json.load(response)
    except urllib.error.HTTPError as exc:
        raise SystemExit(f"ElevenLabs HTTP {exc.code}. Check the key, permissions, quota and voice access.") from None
    except (OSError, ValueError, urllib.error.URLError):
        raise SystemExit("Could not read ElevenLabs response. Check network and request history before retrying.") from None


def check_voice():
    voice = request("voices/" + VOICE)
    if voice.get("voice_id") != VOICE:
        raise SystemExit("Pepe voice ID mismatch. Stopping without synthesis.")
    print("Voice verified:", voice["name"], VOICE)


def word_timings(alignment):
    chars = alignment["characters"]
    starts = alignment["character_start_times_seconds"]
    ends = alignment["character_end_times_seconds"]
    if not chars or len(chars) != len(starts) or len(chars) != len(ends):
        raise ValueError("Incomplete character timing data")
    words = []
    pending = None
    prev = 0
    for char, start, end in zip(chars, starts, ends):
        if not (prev <= start <= end and math.isfinite(end)):
            raise ValueError("Invalid character timing")
        prev = start
        if char.isspace():
            pending = None
        else:
            if pending is None:
                pending = {"text": "", "type": "word", "start": start, "end": end}
                words.append(pending)
            pending["text"] += char
            pending["end"] = end
    if not words:
        raise ValueError("No words in alignment")
    return words


def prepare(source, out, words=None):
    wav = out / "voice.wav"
    subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-nostdin", "-v", "error", "-n",
                    "-i", str(source.resolve()), "-vn", "-ac", "1", "-ar", str(RATE),
                    "-c:a", "pcm_s16le", str(wav)], check=True)
    with wave.open(str(wav), "rb") as audio:
        samples = np.frombuffer(audio.readframes(audio.getnframes()), dtype="<i2") / 32768.
    if not samples.size:
        raise ValueError("Empty narration")
    block = RATE // 30
    padded = np.pad(samples, (0, -samples.size % block))
    np.save(out / "amp.npy", np.std(padded.reshape(-1, block), axis=1))
    if words is not None:
        if words[-1]["end"] > samples.size / RATE + 0.15:
            raise ValueError("Alignment longer than audio. Check the saved response.")
        (out / "words.json").write_text(json.dumps(words, ensure_ascii=False), encoding="utf-8")
    print(f"{wav} | {samples.size / RATE:.3f} s | {len(padded) // block} frames at 30 fps")


def unpack(data, out):
    mp3 = out / "voice.mp3"
    mp3.write_bytes(base64.b64decode(data["audio_base64"], validate=True))
    alignment = data.get("alignment") or data.get("normalized_alignment")
    if not alignment:
        raise SystemExit("Audio saved without timings. Align the existing recording. Do not resynthesize.")
    (out / "alignment.json").write_text(json.dumps(alignment), encoding="utf-8")
    prepare(mp3, out, word_timings(alignment))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="mode", required=True)
    commands.add_parser("check", help="Read Pepe metadata only, without generating speech.")
    for mode in ("plan", "generate", "recording"):
        p = commands.add_parser(mode)
        p.add_argument("source", type=Path)
        if mode != "plan":
            p.add_argument("take", help="New folder name inside outputs/")
        if mode == "generate":
            p.add_argument("--approve-credits", action="store_true", required=True)
    args = parser.parse_args()
    if args.mode == "check":
        return check_voice()
    if not args.source.is_file():
        parser.error("Missing input file")
    if args.mode != "recording":
        text = args.source.read_text(encoding="utf-8-sig").strip()
        if not text or len(text) > 2000:
            parser.error("Use a nonempty, approved narration segment of up to 2000 characters.")
        print("Pepe - The Novel Narrator", VOICE, MODEL, "fil", len(text), "characters")
        if args.mode == "plan":
            return
    if Path(args.take).name != args.take or args.take in ("", ".", ".."):
        parser.error("Use one folder name")
    out = ROOT / "outputs" / args.take
    if out.exists():
        parser.error("Take already exists. Check the saved files before any new request.")
    if args.mode == "recording":
        out.mkdir(parents=True)
        prepare(args.source, out)
        print("Align this recording separately before captioning.")
        return
    check_voice()
    out.mkdir(parents=True)
    (out / "request.txt").write_text(text, encoding="utf-8")
    # One POST only. An interrupted request may still consume credits.
    result = request("text-to-dialogue/with-timestamps?output_format=mp3_44100_128", {
        "inputs": [{"text": text, "voice_id": VOICE}], "language_code": "fil", "model_id": MODEL})
    unpack(result, out)


if __name__ == "__main__":
    main()
