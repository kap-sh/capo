"""Generated from Smithy shape ``com.amazonaws.codecommit#GetApprovalRuleTemplateOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_codecommit.errors import DeserializationError

if TYPE_CHECKING:
    import capo_codecommit.types.approval_rule_template


class GetApprovalRuleTemplateOutput(TypedDict, closed=True):
    approval_rule_template: (
        "capo_codecommit.types.approval_rule_template.ApprovalRuleTemplate"
    )
    """<p>The content and structure of the approval rule template.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetApprovalRuleTemplateOutput:
    out: GetApprovalRuleTemplateOutput = {}  # type: ignore[typeddict-item]
    if data.get("approvalRuleTemplate") is not None:
        import capo_codecommit.types.approval_rule_template

        out["approval_rule_template"] = (
            capo_codecommit.types.approval_rule_template._deserialize_aws_json_1_1(
                data["approvalRuleTemplate"]
            )
        )
    else:
        raise DeserializationError(
            "GetApprovalRuleTemplateOutput.approval_rule_template required"
        )
    return out
