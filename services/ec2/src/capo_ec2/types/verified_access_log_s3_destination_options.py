"""Generated from Smithy shape ``com.amazonaws.ec2#VerifiedAccessLogS3DestinationOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.string


class VerifiedAccessLogS3DestinationOptions(TypedDict, closed=True):
    enabled: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether logging is enabled.</p>"""
    bucket_name: NotRequired["capo_ec2.types.string.String"]
    """<p>The bucket name.</p>"""
    prefix: NotRequired["capo_ec2.types.string.String"]
    """<p>The bucket prefix.</p>"""
    bucket_owner: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Amazon Web Services account that owns the Amazon S3 bucket.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: VerifiedAccessLogS3DestinationOptions,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "enabled" in value:
        pairs.append((f"{key_prefix}Enabled", "true" if value["enabled"] else "false"))
    if "bucket_name" in value:
        pairs.append((f"{key_prefix}BucketName", str(value["bucket_name"])))
    if "prefix" in value:
        pairs.append((f"{key_prefix}Prefix", str(value["prefix"])))
    if "bucket_owner" in value:
        pairs.append((f"{key_prefix}BucketOwner", str(value["bucket_owner"])))
