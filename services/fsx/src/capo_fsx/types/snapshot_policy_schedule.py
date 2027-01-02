"""Generated from Smithy shape ``com.amazonaws.fsx#SnapshotPolicySchedule``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.snapmirror_label
    import capo_fsx.types.snapshot_policy_retention_period
    import capo_fsx.types.snapshot_policy_schedule_count
    import capo_fsx.types.snapshot_policy_schedule_name
    import capo_fsx.types.snapshot_policy_schedule_prefix


class SnapshotPolicySchedule(TypedDict, closed=True):
    name: NotRequired[
        "capo_fsx.types.snapshot_policy_schedule_name.SnapshotPolicyScheduleName"
    ]
    """<p>The name of the ONTAP schedule that determines when snapshots are created.</p>"""
    count: NotRequired[
        "capo_fsx.types.snapshot_policy_schedule_count.SnapshotPolicyScheduleCount"
    ]
    """<p>The number of snapshots to retain for the schedule.</p>"""
    prefix: NotRequired[
        "capo_fsx.types.snapshot_policy_schedule_prefix.SnapshotPolicySchedulePrefix"
    ]
    """<p>The prefix for the schedule to use when creating snapshots.</p>"""
    snapmirror_label: NotRequired["capo_fsx.types.snapmirror_label.SnapmirrorLabel"]
    """<p>The SnapMirror label to assign to the snapshots that the schedule creates. SnapMirror policies use labels to select which snapshots to replicate to a destination volume.</p>"""
    retention_period: NotRequired[
        "capo_fsx.types.snapshot_policy_retention_period.SnapshotPolicyRetentionPeriod"
    ]
    """<p>The length of time that the snapshots that the schedule creates are locked. This setting applies only to volumes that have snapshot locking enabled.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SnapshotPolicySchedule) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "count" in value:
        out["Count"] = value["count"]
    if "prefix" in value:
        out["Prefix"] = value["prefix"]
    if "snapmirror_label" in value:
        out["SnapmirrorLabel"] = value["snapmirror_label"]
    if "retention_period" in value:
        import capo_fsx.types.snapshot_policy_retention_period

        out["RetentionPeriod"] = (
            capo_fsx.types.snapshot_policy_retention_period._serialize_aws_json_1_1(
                value["retention_period"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> SnapshotPolicySchedule:
    out: SnapshotPolicySchedule = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Count") is not None:
        out["count"] = data["Count"]
    if data.get("Prefix") is not None:
        out["prefix"] = data["Prefix"]
    if data.get("SnapmirrorLabel") is not None:
        out["snapmirror_label"] = data["SnapmirrorLabel"]
    if data.get("RetentionPeriod") is not None:
        import capo_fsx.types.snapshot_policy_retention_period

        out["retention_period"] = (
            capo_fsx.types.snapshot_policy_retention_period._deserialize_aws_json_1_1(
                data["RetentionPeriod"]
            )
        )
    return out
