"""Generated from Smithy shape ``com.amazonaws.lightsail#AutoSnapshotDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.attached_disk_list
    import capo_lightsail.types.auto_snapshot_status
    import capo_lightsail.types.iso_date
    import capo_lightsail.types.string


class AutoSnapshotDetails(TypedDict, closed=True):
    date: NotRequired["capo_lightsail.types.string.string"]
    """<p>The date of the automatic snapshot in <code>YYYY-MM-DD</code> format.</p>"""
    created_at: NotRequired["capo_lightsail.types.iso_date.IsoDate"]
    """<p>The timestamp when the automatic snapshot was created.</p>"""
    status: NotRequired["capo_lightsail.types.auto_snapshot_status.AutoSnapshotStatus"]
    """<p>The status of the automatic snapshot.</p>"""
    from_attached_disks: NotRequired[
        "capo_lightsail.types.attached_disk_list.AttachedDiskList"
    ]
    """<p>An array of objects that describe the block storage disks attached to the instance when the automatic snapshot was created.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AutoSnapshotDetails:
    out: AutoSnapshotDetails = {}  # type: ignore[typeddict-item]
    if data.get("date") is not None:
        out["date"] = data["date"]
    if data.get("createdAt") is not None:
        import capo_lightsail.types.iso_date

        out["created_at"] = capo_lightsail.types.iso_date._deserialize_aws_json_1_1(
            data["createdAt"]
        )
    if data.get("status") is not None:
        import capo_lightsail.types.auto_snapshot_status

        out["status"] = (
            capo_lightsail.types.auto_snapshot_status._deserialize_aws_json_1_1(
                data["status"]
            )
        )
    if data.get("fromAttachedDisks") is not None:
        import capo_lightsail.types.attached_disk_list

        out["from_attached_disks"] = (
            capo_lightsail.types.attached_disk_list._deserialize_aws_json_1_1(
                data["fromAttachedDisks"]
            )
        )
    return out
