"""Generated from Smithy shape ``com.amazonaws.codecommit#Approval``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.approval_state
    import capo_codecommit.types.arn


class Approval(TypedDict, closed=True):
    user_arn: NotRequired["capo_codecommit.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the user.</p>"""
    approval_state: NotRequired["capo_codecommit.types.approval_state.ApprovalState"]
    """<p>The state of the approval, APPROVE or REVOKE. REVOKE states are not stored.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Approval:
    out: Approval = {}  # type: ignore[typeddict-item]
    if data.get("userArn") is not None:
        out["user_arn"] = data["userArn"]
    if data.get("approvalState") is not None:
        import capo_codecommit.types.approval_state

        out["approval_state"] = (
            capo_codecommit.types.approval_state._deserialize_aws_json_1_1(
                data["approvalState"]
            )
        )
    return out
