"""Generated from Smithy shape ``com.amazonaws.fsx#SnapshotPolicyIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.snapshot_policy_id

SnapshotPolicyIds: TypeAlias = list[
    "capo_fsx.types.snapshot_policy_id.SnapshotPolicyId"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SnapshotPolicyIds) -> list:
    return list(value)
