"""Generated from Smithy shape ``com.amazonaws.codecommit#DeleteBranchOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.branch_info


class DeleteBranchOutput(TypedDict, closed=True):
    deleted_branch: NotRequired["capo_codecommit.types.branch_info.BranchInfo"]
    """<p>Information about the branch deleted by the operation, including the branch name and the commit ID that was the tip of the branch.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteBranchOutput:
    out: DeleteBranchOutput = {}  # type: ignore[typeddict-item]
    if data.get("deletedBranch") is not None:
        import capo_codecommit.types.branch_info

        out["deleted_branch"] = (
            capo_codecommit.types.branch_info._deserialize_aws_json_1_1(
                data["deletedBranch"]
            )
        )
    return out
