"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#VoiceConnectorSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.s3_bucket_name


class VoiceConnectorSettings(TypedDict, closed=True):
    cdr_bucket: NotRequired["capo_chime_sdk_voice.types.s3_bucket_name.S3BucketName"]
    """<p>The S3 bucket that stores the Voice Connector's call detail records.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: VoiceConnectorSettings) -> dict:
    out: dict = {}
    if "cdr_bucket" in value:
        out["CdrBucket"] = value["cdr_bucket"]
    return out


def _deserialize_json(data: dict) -> VoiceConnectorSettings:
    out: VoiceConnectorSettings = {}  # type: ignore[typeddict-item]
    if data.get("CdrBucket") is not None:
        out["cdr_bucket"] = data["CdrBucket"]
    return out
