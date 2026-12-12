"""Generated from Smithy shape ``com.amazonaws.partnercentralanalytics#ListDataSubscriptionsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_analytics.types.catalog
    import capo_partnercentral_analytics.types.next_token


class ListDataSubscriptionsInput(TypedDict, closed=True):
    catalog: "capo_partnercentral_analytics.types.catalog.Catalog"
    """The catalog whose subscriptions to list."""
    max_results: NotRequired["int"]
    """The maximum number of subscriptions to return per page."""
    next_token: NotRequired["capo_partnercentral_analytics.types.next_token.NextToken"]
    """Opaque pagination token from a previous response."""


# --- restJson1 ser/de ---
def serialize_json(value: ListDataSubscriptionsInput) -> dict:
    out: dict = {}
    out["catalog"] = value["catalog"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListDataSubscriptionsInput:
    out: ListDataSubscriptionsInput = {}  # type: ignore[typeddict-item]
    if data.get("catalog") is not None:
        out["catalog"] = data["catalog"]
    else:
        out["catalog"] = ""
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
