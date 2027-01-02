"""Generated from Smithy shape ``com.amazonaws.sustainability#TimeGranularity``."""

from typing import Literal, TypeAlias

"""<p>Specifies the time period over which environmental impact data is aggregated.</p>"""
TimeGranularity: TypeAlias = Literal[
    "YEARLY_CALENDAR",
    "YEARLY_FISCAL",
    "QUARTERLY_CALENDAR",
    "QUARTERLY_FISCAL",
    "MONTHLY",
]


# --- restJson1 ser/de ---
def _serialize_json(value: TimeGranularity) -> str:
    return value
