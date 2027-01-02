"""Generated from Smithy shape ``com.amazonaws.savingsplans#SavingsPlanOfferingFilterAttribute``."""

from typing import Literal, TypeAlias

SavingsPlanOfferingFilterAttribute: TypeAlias = Literal[
    "region",
    "instanceFamily",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SavingsPlanOfferingFilterAttribute) -> str:
    return value
