"""Generated from Smithy shape ``com.amazonaws.fsx#CloneConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.snapshot_id
    import capo_fsx.types.volume_id


class CloneConfiguration(TypedDict, closed=True):
    parent_volume_id: NotRequired["capo_fsx.types.volume_id.VolumeId"]
    """<p>The ID of the parent volume that the clone was created from.</p>"""
    snapshot_id: NotRequired["capo_fsx.types.snapshot_id.SnapshotId"]
    """<p>The ID of the snapshot of the parent volume that the clone was created from, if you specified one when you created the clone.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: CloneConfiguration) -> dict:
    out: dict = {}
    if "parent_volume_id" in value:
        out["ParentVolumeId"] = value["parent_volume_id"]
    if "snapshot_id" in value:
        out["SnapshotId"] = value["snapshot_id"]
    return out


def deserialize_aws_json_1_1(data: dict) -> CloneConfiguration:
    out: CloneConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("ParentVolumeId") is not None:
        out["parent_volume_id"] = data["ParentVolumeId"]
    if data.get("SnapshotId") is not None:
        out["snapshot_id"] = data["SnapshotId"]
    return out
