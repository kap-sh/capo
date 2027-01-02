"""Generated from Smithy shape ``com.amazonaws.georoutes#DayOfWeek``."""

from typing import Literal, TypeAlias

DayOfWeek: TypeAlias = Literal[
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DayOfWeek) -> str:
    return value
