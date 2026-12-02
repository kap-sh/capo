"""Generated from Smithy shape ``com.amazonaws.wafv2#ListEventActorsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.event_actor_summary_list
    import capo_wafv2.types.event_next_marker


class ListEventActorsResponse(TypedDict, closed=True):
    event_actors: "capo_wafv2.types.event_actor_summary_list.EventActorSummaryList"
    """<p>The list of event actor summaries.</p>"""
    next_marker: NotRequired["capo_wafv2.types.event_next_marker.EventNextMarker"]
    """<p>When you request a list of objects with a <code>Limit</code> setting, if the number of objects that are still available for retrieval exceeds the limit, WAF returns a <code>NextMarker</code> value in the response. To retrieve the next batch of objects, provide the marker from the prior call in your next request.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ListEventActorsResponse) -> dict:
    out: dict = {}
    import capo_wafv2.types.event_actor_summary_list

    out["EventActors"] = (
        capo_wafv2.types.event_actor_summary_list.serialize_aws_json_1_1(
            value["event_actors"]
        )
    )
    if "next_marker" in value:
        out["NextMarker"] = value["next_marker"]
    return out


def deserialize_aws_json_1_1(data: dict) -> ListEventActorsResponse:
    out: ListEventActorsResponse = {}  # type: ignore[typeddict-item]
    if data.get("EventActors") is not None:
        import capo_wafv2.types.event_actor_summary_list

        out["event_actors"] = (
            capo_wafv2.types.event_actor_summary_list.deserialize_aws_json_1_1(
                data["EventActors"]
            )
        )
    else:
        out["event_actors"] = []
    if data.get("NextMarker") is not None:
        out["next_marker"] = data["NextMarker"]
    return out
