"""Generated from Smithy shape ``com.amazonaws.polly#Recording``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_polly.errors import DeserializationError

if TYPE_CHECKING:
    import capo_polly.types.audio_format
    import capo_polly.types.recording_data


class Recording(TypedDict, closed=True):
    format: "capo_polly.types.audio_format.AudioFormat"
    """<p>The audio format of the recording: <code>wav</code>, <code>flac</code>, <code>ogg_vorbis</code>, or <code>mp3</code>. The format must match the audio data.</p>"""
    data: "capo_polly.types.recording_data.RecordingData"
    """<p>The audio source of the recording. Specify either an Amazon S3 object or the audio data.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Recording) -> dict:
    out: dict = {}
    import capo_polly.types.audio_format

    out["Format"] = capo_polly.types.audio_format._serialize_json(value["format"])
    import capo_polly.types.recording_data

    out["Data"] = capo_polly.types.recording_data._serialize_json(value["data"])
    return out


def _deserialize_json(data: dict) -> Recording:
    out: Recording = {}  # type: ignore[typeddict-item]
    if data.get("Format") is not None:
        import capo_polly.types.audio_format

        out["format"] = capo_polly.types.audio_format._deserialize_json(data["Format"])
    else:
        import typing

        out["format"] = typing.cast("capo_polly.types.audio_format.AudioFormat", "")
    if data.get("Data") is not None:
        import capo_polly.types.recording_data

        out["data"] = capo_polly.types.recording_data._deserialize_json(data["Data"])
    else:
        raise DeserializationError("Recording.data required")
    return out


def _redact_sensitive(value: Recording) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "data" in value:
        import capo_polly.types.recording_data

        out["data"] = capo_polly.types.recording_data._redact_sensitive(value["data"])
    return out
