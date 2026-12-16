# Pepe narration in ANIKUWENTO Cloud

Use **Pepe - The Novel Narrator** (`rtQi7gnMAQrJKwb841Tl`) with `eleven_v4` and Filipino (`fil`). Use an approved recording when provided. Never substitute a voice or model without asking. Follow the story and timeline approvals in [AGENTS.md](AGENTS.md).

## One-time connection

In the private ANIKUWENTO environment, use an HTTP secret named `ELEVENLABS_API_KEY` scoped to `api.elevenlabs.io` only. Enter the value directly in the Cloud settings. Keep the key out of chat, Git, scripts, command arguments and logs. Use an ElevenLabs key scoped to reading the selected voice and synthesizing speech with timestamps. Set a credit limit in ElevenLabs. Keep unrestricted internet off.

## Checks

Run from the checkout root. The first two commands work offline. The third requests voice metadata only. Never add these requests to automatic startup.

```sh
.venv/bin/python scripts/test_narration.py
.venv/bin/python scripts/narration.py plan Sulat/story.txt
.venv/bin/python scripts/narration.py check
```

The example story is already narrated. For new episodes, save only the approved spoken text to a private file under `outputs/`. Use `plan` with that file to check the character count. A character count is not a price quote.

## One approved take

Only after the user explicitly authorizes ElevenLabs credits for the script, use a new take name and one request. A failed or interrupted request might still be billed. Check the take directory and ElevenLabs history before retrying. Never run a paid example as a setup test.

```sh
.venv/bin/python scripts/narration.py generate outputs/approved.txt episode-01 --approve-credits
```

This uses the [dialogue endpoint with timestamps](https://elevenlabs.io/docs/api-reference/text-to-dialogue/convert-with-timestamps) for one narrator. Keep each segment within 2,000 characters. The ignored `outputs/episode-01/` folder holds the source, MP3, character alignment, 24 kHz mono PCM WAV, word timings in seconds and amplitude data at 30 fps. Inspect the actual timing and word boundaries, particularly direction tags and punctuation. If alignment is missing, use the saved recording for alignment. Adjust timing after any audio edits. Never apply the old episode's cuts or word groups to a new narration.

For an existing recording, run `.venv/bin/python scripts/narration.py recording path/to/recording.mp3 episode-02`. This prepares the WAV and amplitude data offline. Supply matching word timings separately. Deliver approved audio and timing files privately before moving to a different Cloud chat. Ignored files do not travel through Git.
