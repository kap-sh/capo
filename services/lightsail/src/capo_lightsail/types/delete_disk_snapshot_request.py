"""Generated from Smithy shape ``com.amazonaws.lightsail#DeleteDiskSnapshotRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.resource_name


class DeleteDiskSnapshotRequest(TypedDict, closed=True):
    disk_snapshot_name: "capo_lightsail.types.resource_name.ResourceName"
    """<p>The name of the disk snapshot you want to delete (<code>my-disk-snapshot</code>).</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteDiskSnapshotRequest) -> dict:
    out: dict = {}
    out["diskSnapshotName"] = value["disk_snapshot_name"]
    return out
