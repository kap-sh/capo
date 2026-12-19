"""Generated from Smithy shape ``com.amazonaws.sesv2#ListRecommendationEventsResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.next_token
    import capo_sesv2.types.recommendation_event_list


class ListRecommendationEventsResponse(TypedDict, closed=True):
    events: "capo_sesv2.types.recommendation_event_list.RecommendationEventList"
    """<p>The events on this page. An empty page can still include a <code>NextToken</code>.</p>"""
    next_token: NotRequired["capo_sesv2.types.next_token.NextToken"]
    """<p>A token that indicates that there are additional events to list. To view additional events, issue another request to <code>ListRecommendationEvents</code>, and pass this token in the <code>NextToken</code> parameter. A page can contain fewer events than the page size, or none, and still include a token. The last page has no token.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListRecommendationEventsResponse) -> dict:
    out: dict = {}
    import capo_sesv2.types.recommendation_event_list

    out["Events"] = capo_sesv2.types.recommendation_event_list.serialize_json(
        value["events"]
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListRecommendationEventsResponse:
    out: ListRecommendationEventsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Events") is not None:
        import capo_sesv2.types.recommendation_event_list

        out["events"] = capo_sesv2.types.recommendation_event_list.deserialize_json(
            data["Events"]
        )
    else:
        out["events"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


def redact_sensitive(value: ListRecommendationEventsResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "events" in value:
        import capo_sesv2.types.recommendation_event_list

        out["events"] = capo_sesv2.types.recommendation_event_list.redact_sensitive(
            value["events"]
        )
    return out
