"""Generated from Smithy shape ``com.amazonaws.appmonetization#PricingPreferenceOutcome``."""

from typing import Literal, TypeAlias, cast

"""Whether the requested pricing-model preference was used."""
PricingPreferenceOutcome: TypeAlias = Literal[
    "HONORED",
    "NOT_HONORED",
    "NOT_REQUESTED",
]


# --- restJson1 ser/de ---
def serialize_json(value: PricingPreferenceOutcome) -> str:
    return value


def deserialize_json(data: str) -> PricingPreferenceOutcome:
    return cast(PricingPreferenceOutcome, data)
