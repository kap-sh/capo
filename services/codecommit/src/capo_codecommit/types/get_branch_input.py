"""Generated from Smithy shape ``com.amazonaws.codecommit#GetBranchInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.branch_name
    import capo_codecommit.types.repository_name


class GetBranchInput(TypedDict, closed=True):
    repository_name: NotRequired["capo_codecommit.types.repository_name.RepositoryName"]
    """<p>The name of the repository that contains the branch for which you want to retrieve information.</p>"""
    branch_name: NotRequired["capo_codecommit.types.branch_name.BranchName"]
    """<p>The name of the branch for which you want to retrieve information.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetBranchInput) -> dict:
    out: dict = {}
    if "repository_name" in value:
        out["repositoryName"] = value["repository_name"]
    if "branch_name" in value:
        out["branchName"] = value["branch_name"]
    return out
