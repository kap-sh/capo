"""Generated from Smithy shape ``com.amazonaws.amplifygen3#RolloutPreset``."""

from typing import Literal, TypeAlias, cast

RolloutPreset: TypeAlias = Literal[
    "ALL_AT_ONCE",
    "CANARY_10_PERCENT_5_MINUTES",
    "CANARY_10_PERCENT_15_MINUTES",
    "CANARY_10_PERCENT_30_MINUTES",
    "LINEAR_10_PERCENT_EVERY_1_MINUTE",
    "LINEAR_10_PERCENT_EVERY_3_MINUTES",
    "LINEAR_10_PERCENT_EVERY_10_MINUTES",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RolloutPreset) -> str:
    return value


def _deserialize_json(data: str) -> RolloutPreset:
    return cast(RolloutPreset, data)
