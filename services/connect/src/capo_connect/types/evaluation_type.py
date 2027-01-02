"""Generated from Smithy shape ``com.amazonaws.connect#EvaluationType``."""

from typing import Literal, TypeAlias, cast

EvaluationType: TypeAlias = Literal[
    "STANDARD",
    "CALIBRATION",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> EvaluationType:
    return cast(EvaluationType, data)
