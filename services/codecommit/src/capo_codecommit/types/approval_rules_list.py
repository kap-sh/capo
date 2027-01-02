"""Generated from Smithy shape ``com.amazonaws.codecommit#ApprovalRulesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecommit.types.approval_rule

ApprovalRulesList: TypeAlias = list["capo_codecommit.types.approval_rule.ApprovalRule"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ApprovalRulesList:
    import capo_codecommit.types.approval_rule

    out: ApprovalRulesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codecommit.types.approval_rule._deserialize_aws_json_1_1(item))
    return out
