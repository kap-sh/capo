"""Generated from Smithy shape ``com.amazonaws.fsx#SnapshotPolicyFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.snapshot_policy_filter

SnapshotPolicyFilters: TypeAlias = list[
    "capo_fsx.types.snapshot_policy_filter.SnapshotPolicyFilter"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SnapshotPolicyFilters) -> list:
    import capo_fsx.types.snapshot_policy_filter

    out: list = []
    for item in value:
        out.append(capo_fsx.types.snapshot_policy_filter.serialize_aws_json_1_1(item))
    return out


def deserialize_aws_json_1_1(data: list) -> SnapshotPolicyFilters:
    import capo_fsx.types.snapshot_policy_filter

    out: SnapshotPolicyFilters = []
    for item in data:
        if item is None:
            continue
        out.append(capo_fsx.types.snapshot_policy_filter.deserialize_aws_json_1_1(item))
    return out
