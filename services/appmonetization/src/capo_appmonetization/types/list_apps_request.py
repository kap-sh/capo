"""Generated from Smithy shape ``com.amazonaws.appmonetization#ListAppsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.max_results
    import capo_appmonetization.types.next_token


class ListAppsRequest(TypedDict, closed=True):
    max_results: NotRequired["capo_appmonetization.types.max_results.MaxResults"]
    """The maximum number of items to return in a single page. Valid range: 1 to 100."""
    next_token: NotRequired["capo_appmonetization.types.next_token.NextToken"]
    """An opaque pagination token. Pass the value returned in a response back on the next request to retrieve the following page; absent when there are no more results."""


# --- restJson1 ser/de ---
def serialize_json(value: ListAppsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListAppsRequest:
    out: ListAppsRequest = {}  # type: ignore[typeddict-item]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
