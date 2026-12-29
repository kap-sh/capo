# Polly presigned speech URLs

Use `presigned_synthesize_speech` to share a short, non-sensitive utterance.
It returns a `str`. Set an `<audio>` element's `src` to the URL or fetch it
with HTTP GET. The listener needs no AWS credentials.

```python
from capo_polly import AsyncPollyClient


async def speech_url(text: str) -> str:
    async with AsyncPollyClient(region="us-east-1") as polly:
        return await polly.presigned_synthesize_speech(output_format="mp3", text=text, voice_id="Joanna", expire_in=600)
```

With `PollyClient`, use `with` and call the same method without `await`.
If the method is missing, check which `capo_polly` package Python imported.
The repository checkout and the installed version can differ.

- The first three arguments are `output_format`, `text`, and `voice_id`.
  The fourth, `expire_in`, defaults to 3600 seconds. Values outside 1 to 604800
  raise `ValueError`. Temporary credentials can expire sooner.
- The remaining arguments are keyword-only. Use `engine` and `language_code`
  for a compatible voice, `text_type="ssml"` for SSML, and a string such as
  `sample_rate="22050"` for standard MP3 audio. The method also accepts
  `lexicon_names`, `speech_mark_types`, and `config_overrides`.
- Use `"mp3"` for browser playback. For word timings, make a separate
  request with `"json"` and `speech_mark_types=["word"]`. It returns metadata.

## Signing and playback

Capo signs locally. Credential providers may contact AWS to obtain or refresh
credentials. Polly synthesizes the speech on GET. The signing identity needs
`polly:SynthesizeSpeech`. A URL can be generated even if Polly will reject
the voice and engine combination at playback.

Pass the URL unchanged and keep it out of logs. Anyone with the URL can
reuse it until it expires. The text remains readable even after expiry.

## Get audio bytes in Python

Use `synthesize_speech` for direct access to the audio or when the text is
private or too long for a URL. Read the stream inside `async with`. This
example collects the entire clip in memory.

```python
from capo_polly import AsyncPollyClient


async def speech_bytes(polly: AsyncPollyClient, text: str) -> bytes:
    async with polly.synthesize_speech(output_format="mp3", text=text, voice_id="Joanna") as result:
        return b"".join([chunk async for chunk in result["audio_stream"]])
```

## Find voices and formats

From the repository root, use the overview for arguments and `--type` for
the full lists. Run only the lookup the question needs.

```sh
python .claude/skills/op-doc/op_doc.py polly presigned_synthesize_speech
python .claude/skills/op-doc/op_doc.py polly --type VoiceId
python .claude/skills/op-doc/op_doc.py polly --type OutputFormat
```

For live availability in the client's region, call
`await polly.describe_voices(engine="neural", language_code="en-US")`.
This sends a request to AWS and requires `polly:DescribeVoices`.
