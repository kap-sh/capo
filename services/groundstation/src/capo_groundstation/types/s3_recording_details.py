"""Generated from Smithy shape ``com.amazonaws.groundstation#S3RecordingDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_groundstation.types.bucket_arn


class S3RecordingDetails(TypedDict, closed=True):
    bucket_arn: NotRequired["capo_groundstation.types.bucket_arn.BucketArn"]
    """<p>ARN of the bucket used.</p>"""
    key_template: NotRequired["str"]
    """<p>Key template used for the S3 Recording Configuration</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> S3RecordingDetails:
    out: S3RecordingDetails = {}  # type: ignore[typeddict-item]
    if data.get("bucketArn") is not None:
        out["bucket_arn"] = data["bucketArn"]
    if data.get("keyTemplate") is not None:
        out["key_template"] = data["keyTemplate"]
    return out
