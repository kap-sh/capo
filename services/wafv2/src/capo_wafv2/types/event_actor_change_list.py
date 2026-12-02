"""Generated from Smithy shape ``com.amazonaws.wafv2#EventActorChangeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wafv2.types.event_actor_change

EventActorChangeList: TypeAlias = list[
    "capo_wafv2.types.event_actor_change.EventActorChange"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: EventActorChangeList) -> list:
    import capo_wafv2.types.event_actor_change

    out: list = []
    for item in value:
        out.append(capo_wafv2.types.event_actor_change.serialize_aws_json_1_1(item))
    return out


def deserialize_aws_json_1_1(data: list) -> EventActorChangeList:
    import capo_wafv2.types.event_actor_change

    out: EventActorChangeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wafv2.types.event_actor_change.deserialize_aws_json_1_1(item))
    return out
