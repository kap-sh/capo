"""Generated from Smithy shape ``com.amazonaws.pricing#PriceLists``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pricing.types.price_list

PriceLists: TypeAlias = list["capo_pricing.types.price_list.PriceList"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PriceLists:
    import capo_pricing.types.price_list

    out: PriceLists = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pricing.types.price_list._deserialize_aws_json_1_1(item))
    return out
