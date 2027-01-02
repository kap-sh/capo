"""Generated from Smithy shape ``com.amazonaws.connectscheduling#DurationUnit``."""

from typing import Literal, TypeAlias

"""<p>The unit a Duration value is counted in.</p>"""
DurationUnit: TypeAlias = Literal[
    "MINUTES",
    "HOURS",
    "DAYS",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DurationUnit) -> str:
    return value
