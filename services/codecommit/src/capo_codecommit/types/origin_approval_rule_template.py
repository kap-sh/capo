"""Generated from Smithy shape ``com.amazonaws.codecommit#OriginApprovalRuleTemplate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.approval_rule_template_id
    import capo_codecommit.types.approval_rule_template_name


class OriginApprovalRuleTemplate(TypedDict, closed=True):
    approval_rule_template_id: NotRequired[
        "capo_codecommit.types.approval_rule_template_id.ApprovalRuleTemplateId"
    ]
    """<p>The ID of the template that created the approval rule.</p>"""
    approval_rule_template_name: NotRequired[
        "capo_codecommit.types.approval_rule_template_name.ApprovalRuleTemplateName"
    ]
    """<p>The name of the template that created the approval rule.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> OriginApprovalRuleTemplate:
    out: OriginApprovalRuleTemplate = {}  # type: ignore[typeddict-item]
    if data.get("approvalRuleTemplateId") is not None:
        out["approval_rule_template_id"] = data["approvalRuleTemplateId"]
    if data.get("approvalRuleTemplateName") is not None:
        out["approval_rule_template_name"] = data["approvalRuleTemplateName"]
    return out
