"""Generated from Smithy shape ``com.amazonaws.apiportal#ListPortalsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.max_results
    import capo_apiportal.types.next_token


class ListPortalsRequest(TypedDict, closed=True):
    max_results: NotRequired["capo_apiportal.types.max_results.MaxResults"]
    """The maximum number of results to return in one page, from 1 to 100."""
    next_token: NotRequired["capo_apiportal.types.next_token.NextToken"]
    """The pagination token returned by a previous call. Omit it to get the first page."""


# --- restJson1 ser/de ---
def serialize_json(value: ListPortalsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListPortalsRequest:
    out: ListPortalsRequest = {}  # type: ignore[typeddict-item]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
