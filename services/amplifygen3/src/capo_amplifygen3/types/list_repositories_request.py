"""Generated from Smithy shape ``com.amazonaws.amplifygen3#ListRepositoriesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.git_owner_name
    import capo_amplifygen3.types.git_provider
    import capo_amplifygen3.types.max_results
    import capo_amplifygen3.types.next_token


class ListRepositoriesRequest(TypedDict, closed=True):
    provider: "capo_amplifygen3.types.git_provider.GitProvider"
    """<p>The Git provider.</p>"""
    owner: "capo_amplifygen3.types.git_owner_name.GitOwnerName"
    """<p>The account that the Git connection is for. The value depends on the provider:</p> <ul> <li> <p>For GitHub, specify the user or organization name.</p> </li> <li> <p>For GitLab, specify the user name.</p> </li> </ul> <p>To get this value, call ListGitConnections.</p>"""
    max_results: NotRequired["capo_amplifygen3.types.max_results.MaxResults"]
    """<p>The maximum number of results to return in a single response.</p>"""
    next_token: NotRequired["capo_amplifygen3.types.next_token.NextToken"]
    """<p>The pagination token returned in a previous response, used to retrieve the next page of results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListRepositoriesRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListRepositoriesRequest:
    out: ListRepositoriesRequest = {}  # type: ignore[typeddict-item]
    if data.get("Provider") is not None:
        import capo_amplifygen3.types.git_provider

        out["provider"] = capo_amplifygen3.types.git_provider.deserialize_json(
            data["Provider"]
        )
    else:
        import typing

        out["provider"] = typing.cast(
            "capo_amplifygen3.types.git_provider.GitProvider", ""
        )
    if data.get("Owner") is not None:
        out["owner"] = data["Owner"]
    else:
        out["owner"] = ""
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
