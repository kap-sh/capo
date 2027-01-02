"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ListServiceScoreEventsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.next_token
    import capo_resiliencehubv2.types.service_score_event_list


class ListServiceScoreEventsResponse(TypedDict, closed=True):
    events: "capo_resiliencehubv2.types.service_score_event_list.ServiceScoreEventList"
    """<p>The list of score events.</p>"""
    next_token: NotRequired["capo_resiliencehubv2.types.next_token.NextToken"]
    """<p>The token for the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListServiceScoreEventsResponse:
    out: ListServiceScoreEventsResponse = {}  # type: ignore[typeddict-item]
    if data.get("events") is not None:
        import capo_resiliencehubv2.types.service_score_event_list

        out["events"] = (
            capo_resiliencehubv2.types.service_score_event_list._deserialize_json(
                data["events"]
            )
        )
    else:
        out["events"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
