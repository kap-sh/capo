"""Generated from Smithy shape ``com.amazonaws.dlm#CopyIntervalUnitValues``."""

from typing import Literal, TypeAlias, cast

CopyIntervalUnitValues: TypeAlias = Literal[
    "HOURS",
    "DAYS",
]


# --- restJson1 ser/de ---
def _serialize_json(value: CopyIntervalUnitValues) -> str:
    return value


def _deserialize_json(data: str) -> CopyIntervalUnitValues:
    return cast(CopyIntervalUnitValues, data)
