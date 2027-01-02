"""Generated from Smithy shape ``com.amazonaws.georoutes#IsolineOptimizationObjective``."""

from typing import Literal, TypeAlias

IsolineOptimizationObjective: TypeAlias = Literal[
    "AccurateCalculation",
    "BalancedCalculation",
    "FastCalculation",
]


# --- restJson1 ser/de ---
def _serialize_json(value: IsolineOptimizationObjective) -> str:
    return value
