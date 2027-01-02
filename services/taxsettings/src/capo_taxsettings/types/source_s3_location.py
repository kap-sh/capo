"""Generated from Smithy shape ``com.amazonaws.taxsettings#SourceS3Location``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_taxsettings.types.s3_bucket_name
    import capo_taxsettings.types.s3_key


class SourceS3Location(TypedDict, closed=True):
    bucket: "capo_taxsettings.types.s3_bucket_name.S3BucketName"
    """<p>The name of your Amazon S3 bucket that your tax document is located.</p>"""
    key: "capo_taxsettings.types.s3_key.S3Key"
    """<p>The object key of your tax document object in Amazon S3.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SourceS3Location) -> dict:
    out: dict = {}
    out["bucket"] = value["bucket"]
    out["key"] = value["key"]
    return out
