"""Generated from Smithy shape ``com.amazonaws.iot#S3Location``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.s3_bucket
    import capo_iot.types.s3_key
    import capo_iot.types.s3_version


class S3Location(TypedDict, closed=True):
    bucket: NotRequired["capo_iot.types.s3_bucket.S3Bucket"]
    """<p>The S3 bucket.</p>"""
    key: NotRequired["capo_iot.types.s3_key.S3Key"]
    """<p>The S3 key.</p>"""
    version: NotRequired["capo_iot.types.s3_version.S3Version"]
    """<p>The S3 bucket version.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: S3Location) -> dict:
    out: dict = {}
    if "bucket" in value:
        out["bucket"] = value["bucket"]
    if "key" in value:
        out["key"] = value["key"]
    if "version" in value:
        out["version"] = value["version"]
    return out


def _deserialize_json(data: dict) -> S3Location:
    out: S3Location = {}  # type: ignore[typeddict-item]
    if data.get("bucket") is not None:
        out["bucket"] = data["bucket"]
    if data.get("key") is not None:
        out["key"] = data["key"]
    if data.get("version") is not None:
        out["version"] = data["version"]
    return out
