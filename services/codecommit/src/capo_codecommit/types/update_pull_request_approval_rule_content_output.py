"""Generated from Smithy shape ``com.amazonaws.codecommit#UpdatePullRequestApprovalRuleContentOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_codecommit.errors import DeserializationError

if TYPE_CHECKING:
    import capo_codecommit.types.approval_rule


class UpdatePullRequestApprovalRuleContentOutput(TypedDict, closed=True):
    approval_rule: "capo_codecommit.types.approval_rule.ApprovalRule"
    """<p>Information about the updated approval rule.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdatePullRequestApprovalRuleContentOutput:
    out: UpdatePullRequestApprovalRuleContentOutput = {}  # type: ignore[typeddict-item]
    if data.get("approvalRule") is not None:
        import capo_codecommit.types.approval_rule

        out["approval_rule"] = (
            capo_codecommit.types.approval_rule._deserialize_aws_json_1_1(
                data["approvalRule"]
            )
        )
    else:
        raise DeserializationError(
            "UpdatePullRequestApprovalRuleContentOutput.approval_rule required"
        )
    return out
