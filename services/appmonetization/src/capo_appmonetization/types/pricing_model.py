"""Generated from Smithy shape ``com.amazonaws.appmonetization#PricingModel``."""

from typing import Literal, TypeAlias, cast

"""A pricing model for an app."""
PricingModel: TypeAlias = Literal[
    "FLAT",
    "TIERED",
    "PER_USE",
    "PER_USE_SPLIT",
]


# --- restJson1 ser/de ---
def _serialize_json(value: PricingModel) -> str:
    return value


def _deserialize_json(data: str) -> PricingModel:
    return cast(PricingModel, data)
