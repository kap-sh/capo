"""Generated from Smithy shape ``com.amazonaws.fsx#SnapmirrorExportedSnapshot``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.snapmirror_exported_snapshot_name
    import capo_fsx.types.snapshot_id


class SnapmirrorExportedSnapshot(TypedDict, closed=True):
    snapshot_id: NotRequired["capo_fsx.types.snapshot_id.SnapshotId"]
    """<p>The ID of the snapshot, if Amazon FSx manages the snapshot.</p>"""
    snapshot_name: NotRequired[
        "capo_fsx.types.snapmirror_exported_snapshot_name.SnapmirrorExportedSnapshotName"
    ]
    """<p>The name of the snapshot in ONTAP.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SnapmirrorExportedSnapshot) -> dict:
    out: dict = {}
    if "snapshot_id" in value:
        out["SnapshotId"] = value["snapshot_id"]
    if "snapshot_name" in value:
        out["SnapshotName"] = value["snapshot_name"]
    return out


def deserialize_aws_json_1_1(data: dict) -> SnapmirrorExportedSnapshot:
    out: SnapmirrorExportedSnapshot = {}  # type: ignore[typeddict-item]
    if data.get("SnapshotId") is not None:
        out["snapshot_id"] = data["SnapshotId"]
    if data.get("SnapshotName") is not None:
        out["snapshot_name"] = data["SnapshotName"]
    return out
