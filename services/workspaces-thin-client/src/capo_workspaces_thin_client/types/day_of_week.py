"""Generated from Smithy shape ``com.amazonaws.workspacesthinclient#DayOfWeek``."""

from typing import Literal, TypeAlias, cast

DayOfWeek: TypeAlias = Literal[
    "MONDAY",
    "TUESDAY",
    "WEDNESDAY",
    "THURSDAY",
    "FRIDAY",
    "SATURDAY",
    "SUNDAY",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DayOfWeek) -> str:
    return value


def _deserialize_json(data: str) -> DayOfWeek:
    return cast(DayOfWeek, data)
