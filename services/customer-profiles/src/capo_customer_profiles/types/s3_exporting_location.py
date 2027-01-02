"""Generated from Smithy shape ``com.amazonaws.customerprofiles#S3ExportingLocation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.s3_bucket_name
    import capo_customer_profiles.types.s3_key_name


class S3ExportingLocation(TypedDict, closed=True):
    s3_bucket_name: NotRequired[
        "capo_customer_profiles.types.s3_bucket_name.s3BucketName"
    ]
    """<p>The name of the S3 bucket name where Identity Resolution Jobs write result files.</p>"""
    s3_key_name: NotRequired["capo_customer_profiles.types.s3_key_name.s3KeyName"]
    """<p>The S3 key name of the location where Identity Resolution Jobs write result files.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> S3ExportingLocation:
    out: S3ExportingLocation = {}  # type: ignore[typeddict-item]
    if data.get("S3BucketName") is not None:
        out["s3_bucket_name"] = data["S3BucketName"]
    if data.get("S3KeyName") is not None:
        out["s3_key_name"] = data["S3KeyName"]
    return out
