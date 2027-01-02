"""Generated from Smithy shape ``com.amazonaws.fsx#SnapshotPolicyFilterValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.snapshot_policy_filter_value

SnapshotPolicyFilterValues: TypeAlias = list[
    "capo_fsx.types.snapshot_policy_filter_value.SnapshotPolicyFilterValue"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SnapshotPolicyFilterValues) -> list:
    return list(value)
