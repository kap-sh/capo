"""Generated from Smithy shape ``com.amazonaws.codeartifact#ListAllowedRepositoriesForGroupResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeartifact.types.pagination_token
    import capo_codeartifact.types.repository_name_list


class ListAllowedRepositoriesForGroupResult(TypedDict, closed=True):
    allowed_repositories: NotRequired[
        "capo_codeartifact.types.repository_name_list.RepositoryNameList"
    ]
    """<p>The list of allowed repositories for the package group and origin configuration restriction type.</p>"""
    next_token: NotRequired["capo_codeartifact.types.pagination_token.PaginationToken"]
    """<p> The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAllowedRepositoriesForGroupResult:
    out: ListAllowedRepositoriesForGroupResult = {}  # type: ignore[typeddict-item]
    if data.get("allowedRepositories") is not None:
        import capo_codeartifact.types.repository_name_list

        out["allowed_repositories"] = (
            capo_codeartifact.types.repository_name_list._deserialize_json(
                data["allowedRepositories"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
