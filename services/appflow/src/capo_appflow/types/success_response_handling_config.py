"""Generated from Smithy shape ``com.amazonaws.appflow#SuccessResponseHandlingConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appflow.types.bucket_name
    import capo_appflow.types.bucket_prefix


class SuccessResponseHandlingConfig(TypedDict, closed=True):
    bucket_prefix: NotRequired["capo_appflow.types.bucket_prefix.BucketPrefix"]
    """<p>The Amazon S3 bucket prefix.</p>"""
    bucket_name: NotRequired["capo_appflow.types.bucket_name.BucketName"]
    """<p>The name of the Amazon S3 bucket.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SuccessResponseHandlingConfig) -> dict:
    out: dict = {}
    if "bucket_prefix" in value:
        out["bucketPrefix"] = value["bucket_prefix"]
    if "bucket_name" in value:
        out["bucketName"] = value["bucket_name"]
    return out


def _deserialize_json(data: dict) -> SuccessResponseHandlingConfig:
    out: SuccessResponseHandlingConfig = {}  # type: ignore[typeddict-item]
    if data.get("bucketPrefix") is not None:
        out["bucket_prefix"] = data["bucketPrefix"]
    if data.get("bucketName") is not None:
        out["bucket_name"] = data["bucketName"]
    return out
