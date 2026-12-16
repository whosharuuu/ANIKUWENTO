"""Offline tests for the narrator. No network requests or TTS."""
import base64
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import narration as n


class NarrationTest(unittest.TestCase):
    def test_timing(self):
        timing = dict(characters=list("Sa 'yo!"), character_start_times_seconds=list(range(7)),
                      character_end_times_seconds=list(range(1, 8)))
        words = n.word_timings(timing)
        self.assertEqual([w["text"] for w in words], ["Sa", "'yo!"])
        self.assertEqual((words[1]["start"], words[1]["end"]), (3, 7))
        timing["character_end_times_seconds"].pop()
        with self.assertRaises(ValueError):
            n.word_timings(timing)

    def test_offline(self):
        with TemporaryDirectory() as temp, patch.object(n, "ROOT", Path(temp)), patch.object(n, "request") as call:
            script = Path(temp) / "sample.txt"
            script.write_text("Kumusta?", encoding="utf-8")
            with patch.object(sys, "argv", ["narration.py", "plan", str(script)]):
                n.main()
            call.assert_not_called()
            call.side_effect = [{"voice_id": n.VOICE, "name": "Pepe"}, {"audio_base64": "unused"}]
            args = ["narration.py", "generate", str(script), "demo", "--approve-credits"]
            with patch.object(sys, "argv", args), patch.object(n, "unpack") as unpack:
                n.main()
                unpack.assert_called_once()
                self.assertEqual(call.call_count, 2)
                self.assertEqual(call.call_args_list[0].args, ("voices/" + n.VOICE,))
                self.assertEqual(call.call_args.args[1], {"model_id": "eleven_v4", "language_code": "fil",
                    "inputs": [{"text": "Kumusta?", "voice_id": "rtQi7gnMAQrJKwb841Tl"}]})
                with self.assertRaises(SystemExit), patch("sys.stderr"):
                    n.main()
                self.assertEqual(call.call_count, 2)

    def test_real_audio_conversion(self):
        with TemporaryDirectory() as temp:
            out = Path(temp)
            source = n.ROOT / "Sulat" / "fast.wav"
            with n.wave.open(str(source), "rb") as wav:
                frames = wav.getnframes()
                self.assertEqual(wav.getframerate(), n.RATE)
            # Existing short recording as a container probe, with synthetic timing metadata.
            n.unpack({"audio_base64": base64.b64encode(source.read_bytes()),
                      "alignment": {"characters": ["A"], "character_start_times_seconds": [0],
                                    "character_end_times_seconds": [0.1]}}, out)
            self.assertEqual(len(n.np.load(out / "amp.npy")), (frames + 799) // 800)
            self.assertTrue((out / "words.json").exists())

    def test_missing_key(self):
        with patch.dict(n.os.environ, {}, clear=True), self.assertRaises(SystemExit):
            n.check_voice()


if __name__ == "__main__":
    unittest.main()
