"""Generated from Smithy shape ``com.amazonaws.amplifygen3#ListRepositoriesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.next_token
    import capo_amplifygen3.types.repository_list


class ListRepositoriesResponse(TypedDict, closed=True):
    repositories: "capo_amplifygen3.types.repository_list.RepositoryList"
    """<p>The repositories that the connection can access.</p>"""
    next_token: NotRequired["capo_amplifygen3.types.next_token.NextToken"]
    """<p>The token to use in the next request to get the next page of results. This value is absent when there are no more results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListRepositoriesResponse) -> dict:
    out: dict = {}
    import capo_amplifygen3.types.repository_list

    out["Repositories"] = capo_amplifygen3.types.repository_list.serialize_json(
        value["repositories"]
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListRepositoriesResponse:
    out: ListRepositoriesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Repositories") is not None:
        import capo_amplifygen3.types.repository_list

        out["repositories"] = capo_amplifygen3.types.repository_list.deserialize_json(
            data["Repositories"]
        )
    else:
        out["repositories"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
