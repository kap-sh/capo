"""Generated from Smithy shape ``com.amazonaws.applicationsignals#Auditors``."""

from typing import TypeAlias

Auditors: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: Auditors) -> list:
    return list(value)
