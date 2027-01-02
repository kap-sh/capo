"""Generated from Smithy shape ``com.amazonaws.appmonetization#PricingModelCaveatList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appmonetization.types.pricing_model_caveat

PricingModelCaveatList: TypeAlias = list[
    "capo_appmonetization.types.pricing_model_caveat.PricingModelCaveat"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PricingModelCaveatList:
    import capo_appmonetization.types.pricing_model_caveat

    out: PricingModelCaveatList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_appmonetization.types.pricing_model_caveat._deserialize_json(item)
        )
    return out
