"""Generated from Smithy shape ``com.amazonaws.connect#RelatedEventSourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.related_event_source

RelatedEventSourceList: TypeAlias = list[
    "capo_connect.types.related_event_source.RelatedEventSource"
]


# --- restJson1 ser/de ---
def serialize_json(value: RelatedEventSourceList) -> list:
    import capo_connect.types.related_event_source

    out: list = []
    for item in value:
        out.append(capo_connect.types.related_event_source.serialize_json(item))
    return out


def deserialize_json(data: list) -> RelatedEventSourceList:
    import capo_connect.types.related_event_source

    out: RelatedEventSourceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.related_event_source.deserialize_json(item))
    return out
