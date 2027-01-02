"""Generated from Smithy shape ``com.amazonaws.ec2#ImageDiskContainer``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.sensitive_url
    import capo_ec2.types.snapshot_id
    import capo_ec2.types.string
    import capo_ec2.types.user_bucket


class ImageDiskContainer(TypedDict, closed=True):
    description: NotRequired["capo_ec2.types.string.String"]
    """<p>The description of the disk image.</p>"""
    device_name: NotRequired["capo_ec2.types.string.String"]
    """<p>The block device mapping for the disk.</p>"""
    format: NotRequired["capo_ec2.types.string.String"]
    """<p>The format of the disk image being imported.</p> <p>Valid values: <code>OVA</code> | <code>VHD</code> | <code>VHDX</code> | <code>VMDK</code> | <code>RAW</code> </p>"""
    snapshot_id: NotRequired["capo_ec2.types.snapshot_id.SnapshotId"]
    """<p>The ID of the EBS snapshot to be used for importing the snapshot.</p>"""
    url: NotRequired["capo_ec2.types.sensitive_url.SensitiveUrl"]
    """<p>The URL to the Amazon S3-based disk image being imported. The URL can either be a https URL (https://..) or an Amazon S3 URL (s3://..)</p>"""
    user_bucket: NotRequired["capo_ec2.types.user_bucket.UserBucket"]
    """<p>The S3 bucket for the disk image.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ImageDiskContainer, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "description" in value:
        pairs.append((f"{key_prefix}Description", str(value["description"])))
    if "device_name" in value:
        pairs.append((f"{key_prefix}DeviceName", str(value["device_name"])))
    if "format" in value:
        pairs.append((f"{key_prefix}Format", str(value["format"])))
    if "snapshot_id" in value:
        pairs.append((f"{key_prefix}SnapshotId", str(value["snapshot_id"])))
    if "url" in value:
        pairs.append((f"{key_prefix}Url", str(value["url"])))
    if "user_bucket" in value:
        import capo_ec2.types.user_bucket

        capo_ec2.types.user_bucket._serialize_ec2_query(
            value["user_bucket"], pairs, f"{key_prefix}UserBucket"
        )


def _redact_sensitive(value: ImageDiskContainer) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "url" in value:
        out["url"] = "*** Sensitive Data Redacted ***"
    return out
