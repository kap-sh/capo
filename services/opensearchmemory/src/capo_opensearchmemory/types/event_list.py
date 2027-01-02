"""Generated from Smithy shape ``com.amazonaws.opensearchmemory#EventList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_opensearchmemory.types.event

EventList: TypeAlias = list["capo_opensearchmemory.types.event.Event"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> EventList:
    import capo_opensearchmemory.types.event

    out: EventList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_opensearchmemory.types.event._deserialize_aws_json_1_0(item))
    return out


def _redact_sensitive(value: EventList) -> list[Any]:
    import capo_opensearchmemory.types.event

    return [capo_opensearchmemory.types.event._redact_sensitive(item) for item in value]
