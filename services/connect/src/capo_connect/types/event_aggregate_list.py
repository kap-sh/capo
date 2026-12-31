"""Generated from Smithy shape ``com.amazonaws.connect#EventAggregateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.event_aggregate

EventAggregateList: TypeAlias = list[
    "capo_connect.types.event_aggregate.EventAggregate"
]


# --- restJson1 ser/de ---
def serialize_json(value: EventAggregateList) -> list:
    import capo_connect.types.event_aggregate

    out: list = []
    for item in value:
        out.append(capo_connect.types.event_aggregate.serialize_json(item))
    return out


def deserialize_json(data: list) -> EventAggregateList:
    import capo_connect.types.event_aggregate

    out: EventAggregateList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.event_aggregate.deserialize_json(item))
    return out
