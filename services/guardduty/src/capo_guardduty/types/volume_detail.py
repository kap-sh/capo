"""Generated from Smithy shape ``com.amazonaws.guardduty#VolumeDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.integer
    import capo_guardduty.types.string


class VolumeDetail(TypedDict, closed=True):
    volume_arn: NotRequired["capo_guardduty.types.string.String"]
    """<p>EBS volume ARN information.</p>"""
    volume_type: NotRequired["capo_guardduty.types.string.String"]
    """<p>The EBS volume type.</p>"""
    device_name: NotRequired["capo_guardduty.types.string.String"]
    """<p>The device name for the EBS volume.</p>"""
    volume_size_in_gb: NotRequired["capo_guardduty.types.integer.Integer"]
    """<p>EBS volume size in GB.</p>"""
    encryption_type: NotRequired["capo_guardduty.types.string.String"]
    """<p>EBS volume encryption type.</p>"""
    snapshot_arn: NotRequired["capo_guardduty.types.string.String"]
    """<p>Snapshot ARN of the EBS volume.</p>"""
    kms_key_arn: NotRequired["capo_guardduty.types.string.String"]
    """<p>KMS key ARN used to encrypt the EBS volume.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> VolumeDetail:
    out: VolumeDetail = {}  # type: ignore[typeddict-item]
    if data.get("volumeArn") is not None:
        out["volume_arn"] = data["volumeArn"]
    if data.get("volumeType") is not None:
        out["volume_type"] = data["volumeType"]
    if data.get("deviceName") is not None:
        out["device_name"] = data["deviceName"]
    if data.get("volumeSizeInGB") is not None:
        out["volume_size_in_gb"] = data["volumeSizeInGB"]
    if data.get("encryptionType") is not None:
        out["encryption_type"] = data["encryptionType"]
    if data.get("snapshotArn") is not None:
        out["snapshot_arn"] = data["snapshotArn"]
    if data.get("kmsKeyArn") is not None:
        out["kms_key_arn"] = data["kmsKeyArn"]
    return out
