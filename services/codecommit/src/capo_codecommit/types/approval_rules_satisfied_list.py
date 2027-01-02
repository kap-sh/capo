"""Generated from Smithy shape ``com.amazonaws.codecommit#ApprovalRulesSatisfiedList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecommit.types.approval_rule_name

ApprovalRulesSatisfiedList: TypeAlias = list[
    "capo_codecommit.types.approval_rule_name.ApprovalRuleName"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ApprovalRulesSatisfiedList:
    return [item for item in data if item is not None]
