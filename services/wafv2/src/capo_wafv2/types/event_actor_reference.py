"""Generated from Smithy shape ``com.amazonaws.wafv2#EventActorReference``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.entity_id
    import capo_wafv2.types.event_actor_value_string


class EventActorReference(TypedDict, closed=True):
    event_actor_id: NotRequired["capo_wafv2.types.entity_id.EntityId"]
    """<p>The unique identifier of the event actor. You provide this to <a>GetEventActor</a> to retrieve the details of the event actor.</p>"""
    event_actor_value: NotRequired[
        "capo_wafv2.types.event_actor_value_string.EventActorValueString"
    ]
    """<p>The observed identifier of the event actor. For example, a client IP address or an authentication fingerprint.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: EventActorReference) -> dict:
    out: dict = {}
    if "event_actor_id" in value:
        out["EventActorId"] = value["event_actor_id"]
    if "event_actor_value" in value:
        out["EventActorValue"] = value["event_actor_value"]
    return out


def deserialize_aws_json_1_1(data: dict) -> EventActorReference:
    out: EventActorReference = {}  # type: ignore[typeddict-item]
    if data.get("EventActorId") is not None:
        out["event_actor_id"] = data["EventActorId"]
    if data.get("EventActorValue") is not None:
        out["event_actor_value"] = data["EventActorValue"]
    return out
