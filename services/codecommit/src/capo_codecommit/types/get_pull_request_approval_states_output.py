"""Generated from Smithy shape ``com.amazonaws.codecommit#GetPullRequestApprovalStatesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.approval_list


class GetPullRequestApprovalStatesOutput(TypedDict, closed=True):
    approvals: NotRequired["capo_codecommit.types.approval_list.ApprovalList"]
    """<p>Information about users who have approved the pull request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetPullRequestApprovalStatesOutput:
    out: GetPullRequestApprovalStatesOutput = {}  # type: ignore[typeddict-item]
    if data.get("approvals") is not None:
        import capo_codecommit.types.approval_list

        out["approvals"] = (
            capo_codecommit.types.approval_list._deserialize_aws_json_1_1(
                data["approvals"]
            )
        )
    return out
