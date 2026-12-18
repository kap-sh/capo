"""Generated from Smithy shape ``com.amazonaws.appmonetization#ListThirdPartyCostsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.app_id
    import capo_appmonetization.types.max_results
    import capo_appmonetization.types.next_token


class ListThirdPartyCostsRequest(TypedDict, closed=True):
    app_id: "capo_appmonetization.types.app_id.AppId"
    """The ID of the app."""
    max_results: NotRequired["capo_appmonetization.types.max_results.MaxResults"]
    """The maximum number of items to return in a single page. Valid range: 1-100."""
    next_token: NotRequired["capo_appmonetization.types.next_token.NextToken"]
    """An opaque pagination token. Pass the value returned in a response back on the next request to retrieve the following page; absent when there are no more results."""


# --- restJson1 ser/de ---
def serialize_json(value: ListThirdPartyCostsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListThirdPartyCostsRequest:
    out: ListThirdPartyCostsRequest = {}  # type: ignore[typeddict-item]
    if data.get("appId") is not None:
        out["app_id"] = data["appId"]
    else:
        out["app_id"] = ""
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
