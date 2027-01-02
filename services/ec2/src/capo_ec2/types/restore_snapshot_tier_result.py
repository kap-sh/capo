"""Generated from Smithy shape ``com.amazonaws.ec2#RestoreSnapshotTierResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.integer
    import capo_ec2.types.millisecond_date_time
    import capo_ec2.types.string


class RestoreSnapshotTierResult(TypedDict, closed=True):
    snapshot_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the snapshot.</p>"""
    restore_start_time: NotRequired[
        "capo_ec2.types.millisecond_date_time.MillisecondDateTime"
    ]
    """<p>The date and time when the snapshot restore process started.</p>"""
    restore_duration: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>For temporary restores only. The number of days for which the archived snapshot is temporarily restored.</p>"""
    is_permanent_restore: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether the snapshot is permanently restored. <code>true</code> indicates a permanent restore. <code>false</code> indicates a temporary restore.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> RestoreSnapshotTierResult:
    out: RestoreSnapshotTierResult = {}  # type: ignore[typeddict-item]
    child_snapshot_id = el.find("snapshotId")
    if child_snapshot_id is not None:
        out["snapshot_id"] = str(child_snapshot_id.text or "")
    child_restore_start_time = el.find("restoreStartTime")
    if child_restore_start_time is not None:
        import capo_ec2.types.millisecond_date_time

        out["restore_start_time"] = (
            capo_ec2.types.millisecond_date_time._deserialize_ec2_query(
                child_restore_start_time
            )
        )
    child_restore_duration = el.find("restoreDuration")
    if child_restore_duration is not None:
        out["restore_duration"] = int(child_restore_duration.text or "")
    child_is_permanent_restore = el.find("isPermanentRestore")
    if child_is_permanent_restore is not None:
        out["is_permanent_restore"] = (
            child_is_permanent_restore.text or ""
        ).lower() == "true"
    return out
