"""Generated from Smithy shape ``com.amazonaws.amplifygen3#ListBranchesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.branch_list
    import capo_amplifygen3.types.next_token


class ListBranchesResponse(TypedDict, closed=True):
    branches: "capo_amplifygen3.types.branch_list.BranchList"
    """<p>The branches for the environment.</p>"""
    next_token: NotRequired["capo_amplifygen3.types.next_token.NextToken"]
    """<p>The pagination token to use to retrieve the next page of results. This value is null when there are no more results to return.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListBranchesResponse:
    out: ListBranchesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Branches") is not None:
        import capo_amplifygen3.types.branch_list

        out["branches"] = capo_amplifygen3.types.branch_list._deserialize_json(
            data["Branches"]
        )
    else:
        out["branches"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
