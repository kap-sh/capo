"""Generated from Smithy shape ``com.amazonaws.georoutes#MeasurementSystem``."""

from typing import Literal, TypeAlias

MeasurementSystem: TypeAlias = Literal[
    "Metric",
    "Imperial",
]


# --- restJson1 ser/de ---
def _serialize_json(value: MeasurementSystem) -> str:
    return value
