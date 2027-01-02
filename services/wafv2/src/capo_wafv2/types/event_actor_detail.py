"""Generated from Smithy shape ``com.amazonaws.wafv2#EventActorDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_wafv2.errors import DeserializationError

if TYPE_CHECKING:
    import capo_wafv2.types.event_actor_change_list
    import capo_wafv2.types.event_actor_detail_summary
    import capo_wafv2.types.related_event_list


class EventActorDetail(TypedDict, closed=True):
    summary: "capo_wafv2.types.event_actor_detail_summary.EventActorDetailSummary"
    """<p>The latest observed attributes of the event actor.</p>"""
    events: NotRequired["capo_wafv2.types.related_event_list.RelatedEventList"]
    """<p>The API security events that the event actor is associated with. The list contains up to 20 events.</p>"""
    changes: NotRequired[
        "capo_wafv2.types.event_actor_change_list.EventActorChangeList"
    ]
    """<p>The history of changes to the network attributes of the event actor, ordered from oldest to newest. The list contains up to 20 entries.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EventActorDetail:
    out: EventActorDetail = {}  # type: ignore[typeddict-item]
    if data.get("Summary") is not None:
        import capo_wafv2.types.event_actor_detail_summary

        out["summary"] = (
            capo_wafv2.types.event_actor_detail_summary._deserialize_aws_json_1_1(
                data["Summary"]
            )
        )
    else:
        raise DeserializationError("EventActorDetail.summary required")
    if data.get("Events") is not None:
        import capo_wafv2.types.related_event_list

        out["events"] = capo_wafv2.types.related_event_list._deserialize_aws_json_1_1(
            data["Events"]
        )
    if data.get("Changes") is not None:
        import capo_wafv2.types.event_actor_change_list

        out["changes"] = (
            capo_wafv2.types.event_actor_change_list._deserialize_aws_json_1_1(
                data["Changes"]
            )
        )
    return out
