"""Generated from Smithy shape ``com.amazonaws.outposts#PricingOptionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_outposts.types.pricing_option

PricingOptionList: TypeAlias = list["capo_outposts.types.pricing_option.PricingOption"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PricingOptionList:
    import capo_outposts.types.pricing_option

    out: PricingOptionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_outposts.types.pricing_option._deserialize_json(item))
    return out
