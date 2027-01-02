"""Generated from Smithy shape ``com.amazonaws.codecommit#MergeBranchesByFastForwardInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.branch_name
    import capo_codecommit.types.commit_name
    import capo_codecommit.types.repository_name


class MergeBranchesByFastForwardInput(TypedDict, closed=True):
    repository_name: "capo_codecommit.types.repository_name.RepositoryName"
    """<p>The name of the repository where you want to merge two branches.</p>"""
    source_commit_specifier: "capo_codecommit.types.commit_name.CommitName"
    """<p>The branch, tag, HEAD, or other fully qualified reference used to identify a commit (for example, a branch name or a full commit ID).</p>"""
    destination_commit_specifier: "capo_codecommit.types.commit_name.CommitName"
    """<p>The branch, tag, HEAD, or other fully qualified reference used to identify a commit (for example, a branch name or a full commit ID).</p>"""
    target_branch: NotRequired["capo_codecommit.types.branch_name.BranchName"]
    """<p>The branch where the merge is applied.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MergeBranchesByFastForwardInput) -> dict:
    out: dict = {}
    out["repositoryName"] = value["repository_name"]
    out["sourceCommitSpecifier"] = value["source_commit_specifier"]
    out["destinationCommitSpecifier"] = value["destination_commit_specifier"]
    if "target_branch" in value:
        out["targetBranch"] = value["target_branch"]
    return out
