"""Generated from Smithy shape ``com.amazonaws.ec2#ExportTaskS3LocationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.string


class ExportTaskS3LocationRequest(TypedDict, closed=True):
    s3_bucket: NotRequired["capo_ec2.types.string.String"]
    """<p>The destination Amazon S3 bucket.</p>"""
    s3_prefix: NotRequired["capo_ec2.types.string.String"]
    """<p>The prefix (logical hierarchy) in the bucket.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ExportTaskS3LocationRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "s3_bucket" in value:
        pairs.append((f"{key_prefix}S3Bucket", str(value["s3_bucket"])))
    if "s3_prefix" in value:
        pairs.append((f"{key_prefix}S3Prefix", str(value["s3_prefix"])))
