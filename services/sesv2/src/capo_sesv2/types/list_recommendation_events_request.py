"""Generated from Smithy shape ``com.amazonaws.sesv2#ListRecommendationEventsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.max_items
    import capo_sesv2.types.next_token
    import capo_sesv2.types.recommendation_event_type
    import capo_sesv2.types.recommendation_id
    import capo_sesv2.types.sort_order


class ListRecommendationEventsRequest(TypedDict, closed=True):
    recommendation_id: "capo_sesv2.types.recommendation_id.RecommendationId"
    """<p>The ID of the recommendation whose history you want to list.</p>"""
    type: NotRequired[
        "capo_sesv2.types.recommendation_event_type.RecommendationEventType"
    ]
    """<p>Lists only the events of this type. Without it, the list has every type.</p>"""
    sort_order: NotRequired["capo_sesv2.types.sort_order.SortOrder"]
    """<p>The order of the events by <code>Timestamp</code>. The default is <code>DESCENDING</code>, which lists the newest event first.</p>"""
    next_token: NotRequired["capo_sesv2.types.next_token.NextToken"]
    """<p>A token returned from a previous call to <code>ListRecommendationEvents</code> to indicate the position in the list of events.</p>"""
    page_size: NotRequired["capo_sesv2.types.max_items.MaxItems"]
    """<p>The maximum number of events to return in one call. Specify a value between 1 and 100. If the response includes a <code>NextToken</code>, use it to continue listing events.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListRecommendationEventsRequest) -> dict:
    out: dict = {}
    if "type" in value:
        import capo_sesv2.types.recommendation_event_type

        out["Type"] = capo_sesv2.types.recommendation_event_type.serialize_json(
            value["type"]
        )
    if "sort_order" in value:
        import capo_sesv2.types.sort_order

        out["SortOrder"] = capo_sesv2.types.sort_order.serialize_json(
            value["sort_order"]
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "page_size" in value:
        out["PageSize"] = value["page_size"]
    return out


def deserialize_json(data: dict) -> ListRecommendationEventsRequest:
    out: ListRecommendationEventsRequest = {}  # type: ignore[typeddict-item]
    if data.get("RecommendationId") is not None:
        out["recommendation_id"] = data["RecommendationId"]
    else:
        out["recommendation_id"] = ""
    if data.get("Type") is not None:
        import capo_sesv2.types.recommendation_event_type

        out["type"] = capo_sesv2.types.recommendation_event_type.deserialize_json(
            data["Type"]
        )
    if data.get("SortOrder") is not None:
        import capo_sesv2.types.sort_order

        out["sort_order"] = capo_sesv2.types.sort_order.deserialize_json(
            data["SortOrder"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("PageSize") is not None:
        out["page_size"] = data["PageSize"]
    return out
