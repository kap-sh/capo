"""Generated from Smithy shape ``com.amazonaws.continuum#SensitiveThreatTextList``."""

from typing import TypeAlias

SensitiveThreatTextList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def serialize_json(value: SensitiveThreatTextList) -> list:
    return list(value)


def deserialize_json(data: list) -> SensitiveThreatTextList:
    return [item for item in data if item is not None]
