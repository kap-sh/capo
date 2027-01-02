"""Generated from Smithy shape ``com.amazonaws.fsx#SnapshotPolicyFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.snapshot_policy_filter

SnapshotPolicyFilters: TypeAlias = list[
    "capo_fsx.types.snapshot_policy_filter.SnapshotPolicyFilter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SnapshotPolicyFilters) -> list:
    import capo_fsx.types.snapshot_policy_filter

    out: list = []
    for item in value:
        out.append(capo_fsx.types.snapshot_policy_filter._serialize_aws_json_1_1(item))
    return out
