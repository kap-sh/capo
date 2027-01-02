"""Generated from Smithy shape ``com.amazonaws.resiliencehub#AlarmType``."""

from typing import Literal, TypeAlias, cast

AlarmType: TypeAlias = Literal[
    "Metric",
    "Composite",
    "Canary",
    "Logs",
    "Event",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> AlarmType:
    return cast(AlarmType, data)
