"""Generated from Smithy shape ``com.amazonaws.workspacesinstances#CreateVolumeRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces_instances.types.client_token
    import capo_workspaces_instances.types.kms_key_id
    import capo_workspaces_instances.types.non_negative_integer
    import capo_workspaces_instances.types.snapshot_id
    import capo_workspaces_instances.types.string64
    import capo_workspaces_instances.types.tag_specifications
    import capo_workspaces_instances.types.volume_size_in_gb
    import capo_workspaces_instances.types.volume_type_enum


class CreateVolumeRequest(TypedDict, closed=True):
    availability_zone: "capo_workspaces_instances.types.string64.String64"
    """<p>Availability zone for the volume.</p>"""
    client_token: NotRequired[
        "capo_workspaces_instances.types.client_token.ClientToken"
    ]
    """<p>Unique token to prevent duplicate volume creation.</p>"""
    encrypted: NotRequired["bool"]
    """<p>Indicates if the volume should be encrypted.</p>"""
    iops: NotRequired[
        "capo_workspaces_instances.types.non_negative_integer.NonNegativeInteger"
    ]
    """<p>Input/output operations per second for the volume.</p>"""
    kms_key_id: NotRequired["capo_workspaces_instances.types.kms_key_id.KmsKeyId"]
    """<p>KMS key for volume encryption.</p>"""
    size_in_gb: NotRequired[
        "capo_workspaces_instances.types.volume_size_in_gb.VolumeSizeInGB"
    ]
    """<p>Volume size in gigabytes.</p>"""
    snapshot_id: NotRequired["capo_workspaces_instances.types.snapshot_id.SnapshotId"]
    """<p>Source snapshot for volume creation.</p>"""
    tag_specifications: NotRequired[
        "capo_workspaces_instances.types.tag_specifications.TagSpecifications"
    ]
    """<p>Metadata tags for the volume.</p>"""
    throughput: NotRequired[
        "capo_workspaces_instances.types.non_negative_integer.NonNegativeInteger"
    ]
    """<p>Volume throughput performance.</p>"""
    volume_type: NotRequired[
        "capo_workspaces_instances.types.volume_type_enum.VolumeTypeEnum"
    ]
    """<p>Type of EBS volume.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CreateVolumeRequest) -> dict:
    out: dict = {}
    out["AvailabilityZone"] = value["availability_zone"]
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    if "encrypted" in value:
        out["Encrypted"] = value["encrypted"]
    if "iops" in value:
        out["Iops"] = value["iops"]
    if "kms_key_id" in value:
        out["KmsKeyId"] = value["kms_key_id"]
    if "size_in_gb" in value:
        out["SizeInGB"] = value["size_in_gb"]
    if "snapshot_id" in value:
        out["SnapshotId"] = value["snapshot_id"]
    if "tag_specifications" in value:
        import capo_workspaces_instances.types.tag_specifications

        out["TagSpecifications"] = (
            capo_workspaces_instances.types.tag_specifications._serialize_aws_json_1_0(
                value["tag_specifications"]
            )
        )
    if "throughput" in value:
        out["Throughput"] = value["throughput"]
    if "volume_type" in value:
        import capo_workspaces_instances.types.volume_type_enum

        out["VolumeType"] = (
            capo_workspaces_instances.types.volume_type_enum._serialize_aws_json_1_0(
                value["volume_type"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CreateVolumeRequest) -> dict:
    out: dict = {}
    out["AvailabilityZone"] = value["availability_zone"]
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    if "encrypted" in value:
        out["Encrypted"] = value["encrypted"]
    if "iops" in value:
        out["Iops"] = value["iops"]
    if "kms_key_id" in value:
        out["KmsKeyId"] = value["kms_key_id"]
    if "size_in_gb" in value:
        out["SizeInGB"] = value["size_in_gb"]
    if "snapshot_id" in value:
        out["SnapshotId"] = value["snapshot_id"]
    if "tag_specifications" in value:
        import capo_workspaces_instances.types.tag_specifications

        out["TagSpecifications"] = (
            capo_workspaces_instances.types.tag_specifications._serialize_cbor(
                value["tag_specifications"]
            )
        )
    if "throughput" in value:
        out["Throughput"] = value["throughput"]
    if "volume_type" in value:
        import capo_workspaces_instances.types.volume_type_enum

        out["VolumeType"] = (
            capo_workspaces_instances.types.volume_type_enum._serialize_cbor(
                value["volume_type"]
            )
        )
    return out


def _redact_sensitive(value: CreateVolumeRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "client_token" in value:
        out["client_token"] = "*** Sensitive Data Redacted ***"
    if "kms_key_id" in value:
        out["kms_key_id"] = "*** Sensitive Data Redacted ***"
    return out
