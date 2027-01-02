"""Generated from Smithy shape ``com.amazonaws.wafv2#EventActorReferenceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wafv2.types.event_actor_reference

EventActorReferenceList: TypeAlias = list[
    "capo_wafv2.types.event_actor_reference.EventActorReference"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> EventActorReferenceList:
    import capo_wafv2.types.event_actor_reference

    out: EventActorReferenceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_wafv2.types.event_actor_reference._deserialize_aws_json_1_1(item)
        )
    return out
