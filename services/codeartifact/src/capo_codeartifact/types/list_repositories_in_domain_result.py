"""Generated from Smithy shape ``com.amazonaws.codeartifact#ListRepositoriesInDomainResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeartifact.types.pagination_token
    import capo_codeartifact.types.repository_summary_list


class ListRepositoriesInDomainResult(TypedDict, closed=True):
    repositories: NotRequired[
        "capo_codeartifact.types.repository_summary_list.RepositorySummaryList"
    ]
    """<p> The returned list of repositories. </p>"""
    next_token: NotRequired["capo_codeartifact.types.pagination_token.PaginationToken"]
    """<p> If there are additional results, this is the token for the next set of results. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListRepositoriesInDomainResult:
    out: ListRepositoriesInDomainResult = {}  # type: ignore[typeddict-item]
    if data.get("repositories") is not None:
        import capo_codeartifact.types.repository_summary_list

        out["repositories"] = (
            capo_codeartifact.types.repository_summary_list._deserialize_json(
                data["repositories"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
