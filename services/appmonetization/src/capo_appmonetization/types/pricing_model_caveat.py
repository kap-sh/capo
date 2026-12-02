"""Generated from Smithy shape ``com.amazonaws.appmonetization#PricingModelCaveat``."""

from typing import Literal, TypeAlias, cast

"""A caveat on the comparison of pricing models by modeled profit, which is made only with a value estimate. The comparison picks the most profitable pricing model it may choose, or the simplest of those close to it. It may choose only FLAT or TIERED when `planOptions.annualPlanInclusion` is INCLUDE and the request sends neither `planOptions.pricingModelPreference` nor `planOptions.freeTierInclusion` INCLUDE. `pricingModel` need not be its pick, for example when the request sends one of those two."""
PricingModelCaveat: TypeAlias = Literal[
    "CLOSE_CALL",
    "CHECKOUT_DROP_OFF",
]


# --- restJson1 ser/de ---
def serialize_json(value: PricingModelCaveat) -> str:
    return value


def deserialize_json(data: str) -> PricingModelCaveat:
    return cast(PricingModelCaveat, data)
