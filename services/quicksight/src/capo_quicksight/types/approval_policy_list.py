"""Generated from Smithy shape ``com.amazonaws.quicksight#ApprovalPolicyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.approval_policy

ApprovalPolicyList: TypeAlias = list[
    "capo_quicksight.types.approval_policy.ApprovalPolicy"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ApprovalPolicyList:
    import capo_quicksight.types.approval_policy

    out: ApprovalPolicyList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.approval_policy._deserialize_json(item))
    return out
