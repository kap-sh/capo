"""Generated from Smithy shape ``com.amazonaws.codecatalyst#RepositoryInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecatalyst.types.source_repository_branch_string
    import capo_codecatalyst.types.source_repository_name_string


class RepositoryInput(TypedDict, closed=True):
    repository_name: "capo_codecatalyst.types.source_repository_name_string.SourceRepositoryNameString"
    """<p>The name of the source repository.</p>"""
    branch_name: NotRequired[
        "capo_codecatalyst.types.source_repository_branch_string.SourceRepositoryBranchString"
    ]
    """<p>The name of the branch in a source repository.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RepositoryInput) -> dict:
    out: dict = {}
    out["repositoryName"] = value["repository_name"]
    if "branch_name" in value:
        out["branchName"] = value["branch_name"]
    return out
