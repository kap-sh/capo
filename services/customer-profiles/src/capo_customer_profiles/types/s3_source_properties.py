"""Generated from Smithy shape ``com.amazonaws.customerprofiles#S3SourceProperties``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.bucket_name
    import capo_customer_profiles.types.bucket_prefix


class S3SourceProperties(TypedDict, closed=True):
    bucket_name: "capo_customer_profiles.types.bucket_name.BucketName"
    """<p>The Amazon S3 bucket name where the source files are stored.</p>"""
    bucket_prefix: NotRequired[
        "capo_customer_profiles.types.bucket_prefix.BucketPrefix"
    ]
    """<p>The object key for the Amazon S3 bucket in which the source files are stored.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: S3SourceProperties) -> dict:
    out: dict = {}
    out["BucketName"] = value["bucket_name"]
    if "bucket_prefix" in value:
        out["BucketPrefix"] = value["bucket_prefix"]
    return out
