"""Generated from Smithy shape ``com.amazonaws.codecommit#BranchInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.branch_name
    import capo_codecommit.types.commit_id


class BranchInfo(TypedDict, closed=True):
    branch_name: NotRequired["capo_codecommit.types.branch_name.BranchName"]
    """<p>The name of the branch.</p>"""
    commit_id: NotRequired["capo_codecommit.types.commit_id.CommitId"]
    """<p>The ID of the last commit made to the branch.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BranchInfo:
    out: BranchInfo = {}  # type: ignore[typeddict-item]
    if data.get("branchName") is not None:
        out["branch_name"] = data["branchName"]
    if data.get("commitId") is not None:
        out["commit_id"] = data["commitId"]
    return out
