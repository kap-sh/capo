"""Generated from Smithy shape ``com.amazonaws.codecommit#ApprovalRuleTemplateNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecommit.types.approval_rule_template_name

ApprovalRuleTemplateNameList: TypeAlias = list[
    "capo_codecommit.types.approval_rule_template_name.ApprovalRuleTemplateName"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ApprovalRuleTemplateNameList:
    return [item for item in data if item is not None]
