"""Generated from Smithy shape ``com.amazonaws.fsx#SnapmirrorPolicyFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.snapmirror_policy_filter

SnapmirrorPolicyFilters: TypeAlias = list[
    "capo_fsx.types.snapmirror_policy_filter.SnapmirrorPolicyFilter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SnapmirrorPolicyFilters) -> list:
    import capo_fsx.types.snapmirror_policy_filter

    out: list = []
    for item in value:
        out.append(
            capo_fsx.types.snapmirror_policy_filter._serialize_aws_json_1_1(item)
        )
    return out
