"""Generated from Smithy shape ``com.amazonaws.amplifygen3#BranchSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_amplifygen3.types.branch_arn
    import capo_amplifygen3.types.branch_name
    import capo_amplifygen3.types.git_branch_name
    import capo_amplifygen3.types.restore_source_branch


class BranchSummary(TypedDict, closed=True):
    branch_name: "capo_amplifygen3.types.branch_name.BranchName"
    """<p>The name of the branch.</p>"""
    branch_arn: "capo_amplifygen3.types.branch_arn.BranchArn"
    """<p>The Amazon Resource Name (ARN) of the branch.</p>"""
    git_branch_name: NotRequired["capo_amplifygen3.types.git_branch_name.GitBranchName"]
    """<p>The name of the Git branch that the branch was created for. Present only for a branch that was created for a Git branch.</p>"""
    created_at: "datetime.datetime"
    """<p>The time at which the branch was created. The value is in ISO-8601 format.</p>"""
    source_branch: NotRequired[
        "capo_amplifygen3.types.restore_source_branch.RestoreSourceBranch"
    ]
    """<p>The branch that this branch was restored from. Present only for a branch that was created by RestoreBranch.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BranchSummary:
    out: BranchSummary = {}  # type: ignore[typeddict-item]
    if data.get("BranchName") is not None:
        out["branch_name"] = data["BranchName"]
    else:
        out["branch_name"] = ""
    if data.get("BranchArn") is not None:
        out["branch_arn"] = data["BranchArn"]
    else:
        out["branch_arn"] = ""
    if data.get("GitBranchName") is not None:
        out["git_branch_name"] = data["GitBranchName"]
    if data.get("CreatedAt") is not None:
        import capo_amplifygen3.types._prelude.timestamp

        out["created_at"] = capo_amplifygen3.types._prelude.timestamp._deserialize_json(
            data["CreatedAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("SourceBranch") is not None:
        import capo_amplifygen3.types.restore_source_branch

        out["source_branch"] = (
            capo_amplifygen3.types.restore_source_branch._deserialize_json(
                data["SourceBranch"]
            )
        )
    return out
