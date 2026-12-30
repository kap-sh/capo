"""Generated from Smithy shape ``com.amazonaws.inspector2#CisReportFormat``."""

from typing import Literal, TypeAlias

CisReportFormat: TypeAlias = Literal[
    "PDF",
    "CSV",
]


# --- restJson1 ser/de ---
def serialize_json(value: CisReportFormat) -> str:
    return value
