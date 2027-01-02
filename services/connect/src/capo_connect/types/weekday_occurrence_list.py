"""Generated from Smithy shape ``com.amazonaws.connect#WeekdayOccurrenceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.weekday_occurrence_integer

WeekdayOccurrenceList: TypeAlias = list[
    "capo_connect.types.weekday_occurrence_integer.WeekdayOccurrenceInteger"
]


# --- restJson1 ser/de ---
def _serialize_json(value: WeekdayOccurrenceList) -> list:
    return list(value)


def _deserialize_json(data: list) -> WeekdayOccurrenceList:
    return [item for item in data if item is not None]
