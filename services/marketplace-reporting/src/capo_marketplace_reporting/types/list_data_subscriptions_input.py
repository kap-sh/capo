"""Generated from Smithy shape ``com.amazonaws.marketplacereporting#ListDataSubscriptionsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_reporting.types.next_token


class ListDataSubscriptionsInput(TypedDict, closed=True):
    max_results: NotRequired["int"]
    """The maximum number of subscriptions to return per page."""
    next_token: NotRequired["capo_marketplace_reporting.types.next_token.NextToken"]
    """Opaque pagination token from a previous response."""


# --- restJson1 ser/de ---
def serialize_json(value: ListDataSubscriptionsInput) -> dict:
    out: dict = {}
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListDataSubscriptionsInput:
    out: ListDataSubscriptionsInput = {}  # type: ignore[typeddict-item]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
