"""Generated from Smithy shape ``com.amazonaws.fsx#SnapshotPolicies``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.snapshot_policy

SnapshotPolicies: TypeAlias = list["capo_fsx.types.snapshot_policy.SnapshotPolicy"]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SnapshotPolicies) -> list:
    import capo_fsx.types.snapshot_policy

    out: list = []
    for item in value:
        out.append(capo_fsx.types.snapshot_policy.serialize_aws_json_1_1(item))
    return out


def deserialize_aws_json_1_1(data: list) -> SnapshotPolicies:
    import capo_fsx.types.snapshot_policy

    out: SnapshotPolicies = []
    for item in data:
        if item is None:
            continue
        out.append(capo_fsx.types.snapshot_policy.deserialize_aws_json_1_1(item))
    return out
