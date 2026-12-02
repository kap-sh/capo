"""Generated from Smithy shape ``com.amazonaws.amplifygen3#ListGitBranchesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.git_branch_list
    import capo_amplifygen3.types.next_token


class ListGitBranchesResponse(TypedDict, closed=True):
    branches: "capo_amplifygen3.types.git_branch_list.GitBranchList"
    """<p>The branches of the repository.</p>"""
    next_token: NotRequired["capo_amplifygen3.types.next_token.NextToken"]
    """<p>The token to use in the next request to get the next page of results. This value is absent when there are no more results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListGitBranchesResponse) -> dict:
    out: dict = {}
    import capo_amplifygen3.types.git_branch_list

    out["Branches"] = capo_amplifygen3.types.git_branch_list.serialize_json(
        value["branches"]
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListGitBranchesResponse:
    out: ListGitBranchesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Branches") is not None:
        import capo_amplifygen3.types.git_branch_list

        out["branches"] = capo_amplifygen3.types.git_branch_list.deserialize_json(
            data["Branches"]
        )
    else:
        out["branches"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
