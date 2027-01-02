"""Generated from Smithy shape ``com.amazonaws.fsx#SnapmirrorPolicies``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.snapmirror_policy

SnapmirrorPolicies: TypeAlias = list[
    "capo_fsx.types.snapmirror_policy.SnapmirrorPolicy"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SnapmirrorPolicies:
    import capo_fsx.types.snapmirror_policy

    out: SnapmirrorPolicies = []
    for item in data:
        if item is None:
            continue
        out.append(capo_fsx.types.snapmirror_policy._deserialize_aws_json_1_1(item))
    return out
