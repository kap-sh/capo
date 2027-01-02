"""Generated from Smithy shape ``com.amazonaws.dax#EventList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dax.types.event

EventList: TypeAlias = list["capo_dax.types.event.Event"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> EventList:
    import capo_dax.types.event

    out: EventList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_dax.types.event._deserialize_aws_json_1_1(item))
    return out
