"""Generated from Smithy shape ``com.amazonaws.fsx#SnapshotPolicyScheduleList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.snapshot_policy_schedule

SnapshotPolicyScheduleList: TypeAlias = list[
    "capo_fsx.types.snapshot_policy_schedule.SnapshotPolicySchedule"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SnapshotPolicyScheduleList) -> list:
    import capo_fsx.types.snapshot_policy_schedule

    out: list = []
    for item in value:
        out.append(
            capo_fsx.types.snapshot_policy_schedule._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> SnapshotPolicyScheduleList:
    import capo_fsx.types.snapshot_policy_schedule

    out: SnapshotPolicyScheduleList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_fsx.types.snapshot_policy_schedule._deserialize_aws_json_1_1(item)
        )
    return out
