"""Generated from Smithy shape ``com.amazonaws.ec2#UserBucket``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.string


class UserBucket(TypedDict, closed=True):
    s3_bucket: NotRequired["capo_ec2.types.string.String"]
    """<p>The name of the Amazon S3 bucket where the disk image is located.</p>"""
    s3_key: NotRequired["capo_ec2.types.string.String"]
    """<p>The file name of the disk image.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: UserBucket, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "s3_bucket" in value:
        pairs.append((f"{key_prefix}S3Bucket", str(value["s3_bucket"])))
    if "s3_key" in value:
        pairs.append((f"{key_prefix}S3Key", str(value["s3_key"])))
