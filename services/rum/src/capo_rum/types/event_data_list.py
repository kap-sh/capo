"""Generated from Smithy shape ``com.amazonaws.rum#EventDataList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rum.types.event_data

EventDataList: TypeAlias = list["capo_rum.types.event_data.EventData"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EventDataList:
    return [item for item in data if item is not None]
