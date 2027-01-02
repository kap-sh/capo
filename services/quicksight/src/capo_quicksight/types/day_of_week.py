"""Generated from Smithy shape ``com.amazonaws.quicksight#DayOfWeek``."""

from typing import Literal, TypeAlias, cast

DayOfWeek: TypeAlias = Literal[
    "SUNDAY",
    "MONDAY",
    "TUESDAY",
    "WEDNESDAY",
    "THURSDAY",
    "FRIDAY",
    "SATURDAY",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DayOfWeek) -> str:
    return value


def _deserialize_json(data: str) -> DayOfWeek:
    return cast(DayOfWeek, data)
