"""Generated from Smithy shape ``com.amazonaws.polly#RecordingData``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_polly.types.recording_bytes
    import capo_polly.types.s3_url


class RecordingData(TypedDict, closed=True):
    s3_url: NotRequired["capo_polly.types.s3_url.S3Url"]
    """<p>The Amazon S3 URL of the audio object, in the form <code>s3://bucket/key</code>. You need <code>s3:GetObject</code> permission on the object.</p>"""
    bytes: NotRequired["capo_polly.types.recording_bytes.RecordingBytes"]
    """<p>The audio data, passed directly in the request. The data must be in the format that <code>Format</code> specifies and can be up to 5 MB. Amazon Polly doesn't store the audio after it creates the voice, and doesn't return this field in responses.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RecordingData) -> dict:
    out: dict = {}
    if "s3_url" in value:
        out["S3Url"] = value["s3_url"]
    if "bytes" in value:
        import capo_polly.types.recording_bytes

        out["Bytes"] = capo_polly.types.recording_bytes._serialize_json(value["bytes"])
    return out


def _deserialize_json(data: dict) -> RecordingData:
    out: RecordingData = {}  # type: ignore[typeddict-item]
    if data.get("S3Url") is not None:
        out["s3_url"] = data["S3Url"]
    if data.get("Bytes") is not None:
        import capo_polly.types.recording_bytes

        out["bytes"] = capo_polly.types.recording_bytes._deserialize_json(data["Bytes"])
    return out


def _redact_sensitive(value: RecordingData) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "bytes" in value:
        out["bytes"] = "*** Sensitive Data Redacted ***"
    return out
