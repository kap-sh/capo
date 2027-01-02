"""Generated from Smithy shape ``com.amazonaws.wafv2#GetEventActorResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.event_actor_detail


class GetEventActorResponse(TypedDict, closed=True):
    event_actor: NotRequired["capo_wafv2.types.event_actor_detail.EventActorDetail"]
    """<p>The details of the event actor.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetEventActorResponse:
    out: GetEventActorResponse = {}  # type: ignore[typeddict-item]
    if data.get("EventActor") is not None:
        import capo_wafv2.types.event_actor_detail

        out["event_actor"] = (
            capo_wafv2.types.event_actor_detail._deserialize_aws_json_1_1(
                data["EventActor"]
            )
        )
    return out
