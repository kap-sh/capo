"""Generated from Smithy shape ``com.amazonaws.notifications#ListNotificationHubsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_notifications.types.next_token


class ListNotificationHubsRequest(TypedDict, closed=True):
    max_results: NotRequired["int"]
    """<p>The maximum number of records to list in a single response.</p>"""
    next_token: NotRequired["capo_notifications.types.next_token.NextToken"]
    """<p>A pagination token. Set to null to start listing notification hubs from the start.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListNotificationHubsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListNotificationHubsRequest:
    out: ListNotificationHubsRequest = {}  # type: ignore[typeddict-item]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
