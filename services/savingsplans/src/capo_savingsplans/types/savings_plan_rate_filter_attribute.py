"""Generated from Smithy shape ``com.amazonaws.savingsplans#SavingsPlanRateFilterAttribute``."""

from typing import Literal, TypeAlias

SavingsPlanRateFilterAttribute: TypeAlias = Literal[
    "region",
    "instanceFamily",
    "instanceType",
    "productDescription",
    "tenancy",
    "productId",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SavingsPlanRateFilterAttribute) -> str:
    return value
