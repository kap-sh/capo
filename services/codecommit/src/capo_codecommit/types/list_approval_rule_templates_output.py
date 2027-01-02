"""Generated from Smithy shape ``com.amazonaws.codecommit#ListApprovalRuleTemplatesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.approval_rule_template_name_list
    import capo_codecommit.types.next_token


class ListApprovalRuleTemplatesOutput(TypedDict, closed=True):
    approval_rule_template_names: NotRequired[
        "capo_codecommit.types.approval_rule_template_name_list.ApprovalRuleTemplateNameList"
    ]
    """<p>The names of all the approval rule templates found in the Amazon Web Services Region for your Amazon Web Services account.</p>"""
    next_token: NotRequired["capo_codecommit.types.next_token.NextToken"]
    """<p>An enumeration token that allows the operation to batch the next results of the operation.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListApprovalRuleTemplatesOutput:
    out: ListApprovalRuleTemplatesOutput = {}  # type: ignore[typeddict-item]
    if data.get("approvalRuleTemplateNames") is not None:
        import capo_codecommit.types.approval_rule_template_name_list

        out["approval_rule_template_names"] = (
            capo_codecommit.types.approval_rule_template_name_list._deserialize_aws_json_1_1(
                data["approvalRuleTemplateNames"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
