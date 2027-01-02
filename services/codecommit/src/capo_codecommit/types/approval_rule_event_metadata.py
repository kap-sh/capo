"""Generated from Smithy shape ``com.amazonaws.codecommit#ApprovalRuleEventMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.approval_rule_content
    import capo_codecommit.types.approval_rule_id
    import capo_codecommit.types.approval_rule_name


class ApprovalRuleEventMetadata(TypedDict, closed=True):
    approval_rule_name: NotRequired[
        "capo_codecommit.types.approval_rule_name.ApprovalRuleName"
    ]
    """<p>The name of the approval rule.</p>"""
    approval_rule_id: NotRequired[
        "capo_codecommit.types.approval_rule_id.ApprovalRuleId"
    ]
    """<p>The system-generated ID of the approval rule.</p>"""
    approval_rule_content: NotRequired[
        "capo_codecommit.types.approval_rule_content.ApprovalRuleContent"
    ]
    """<p>The content of the approval rule.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ApprovalRuleEventMetadata:
    out: ApprovalRuleEventMetadata = {}  # type: ignore[typeddict-item]
    if data.get("approvalRuleName") is not None:
        out["approval_rule_name"] = data["approvalRuleName"]
    if data.get("approvalRuleId") is not None:
        out["approval_rule_id"] = data["approvalRuleId"]
    if data.get("approvalRuleContent") is not None:
        out["approval_rule_content"] = data["approvalRuleContent"]
    return out
