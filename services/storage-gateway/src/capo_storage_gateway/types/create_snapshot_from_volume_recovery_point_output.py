"""Generated from Smithy shape ``com.amazonaws.storagegateway#CreateSnapshotFromVolumeRecoveryPointOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.snapshot_id
    import capo_storage_gateway.types.string
    import capo_storage_gateway.types.volume_arn


class CreateSnapshotFromVolumeRecoveryPointOutput(TypedDict, closed=True):
    snapshot_id: NotRequired["capo_storage_gateway.types.snapshot_id.SnapshotId"]
    """<p>The ID of the snapshot.</p>"""
    volume_arn: NotRequired["capo_storage_gateway.types.volume_arn.VolumeARN"]
    """<p>The Amazon Resource Name (ARN) of the iSCSI volume target. Use the <a>DescribeStorediSCSIVolumes</a> operation to return to retrieve the TargetARN for specified VolumeARN.</p>"""
    volume_recovery_point_time: NotRequired["capo_storage_gateway.types.string.string"]
    """<p>The time the volume was created from the recovery point.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> CreateSnapshotFromVolumeRecoveryPointOutput:
    out: CreateSnapshotFromVolumeRecoveryPointOutput = {}  # type: ignore[typeddict-item]
    if data.get("SnapshotId") is not None:
        out["snapshot_id"] = data["SnapshotId"]
    if data.get("VolumeARN") is not None:
        out["volume_arn"] = data["VolumeARN"]
    if data.get("VolumeRecoveryPointTime") is not None:
        out["volume_recovery_point_time"] = data["VolumeRecoveryPointTime"]
    return out
