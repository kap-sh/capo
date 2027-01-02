"""Generated from Smithy shape ``com.amazonaws.codecommit#CreatePullRequestApprovalRuleOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_codecommit.errors import DeserializationError

if TYPE_CHECKING:
    import capo_codecommit.types.approval_rule


class CreatePullRequestApprovalRuleOutput(TypedDict, closed=True):
    approval_rule: "capo_codecommit.types.approval_rule.ApprovalRule"
    """<p>Information about the created approval rule.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreatePullRequestApprovalRuleOutput:
    out: CreatePullRequestApprovalRuleOutput = {}  # type: ignore[typeddict-item]
    if data.get("approvalRule") is not None:
        import capo_codecommit.types.approval_rule

        out["approval_rule"] = (
            capo_codecommit.types.approval_rule._deserialize_aws_json_1_1(
                data["approvalRule"]
            )
        )
    else:
        raise DeserializationError(
            "CreatePullRequestApprovalRuleOutput.approval_rule required"
        )
    return out
