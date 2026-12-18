"""Generated from Smithy shape ``com.amazonaws.cloudextensions#ListExtensionsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudextensions.types.max_results
    import capo_cloudextensions.types.next_token


class ListExtensionsInput(TypedDict, closed=True):
    max_results: NotRequired["capo_cloudextensions.types.max_results.MaxResults"]
    """The maximum number of extensions to return in one page."""
    next_token: NotRequired["capo_cloudextensions.types.next_token.NextToken"]
    """The token returned by a previous call, to retrieve the next page of results."""


# --- restJson1 ser/de ---
def serialize_json(value: ListExtensionsInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListExtensionsInput:
    out: ListExtensionsInput = {}  # type: ignore[typeddict-item]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
