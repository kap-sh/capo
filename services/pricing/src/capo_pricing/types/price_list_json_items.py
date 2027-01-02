"""Generated from Smithy shape ``com.amazonaws.pricing#PriceListJsonItems``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pricing.types.synthesized_json_price_list_json_item

PriceListJsonItems: TypeAlias = list[
    "capo_pricing.types.synthesized_json_price_list_json_item.SynthesizedJsonPriceListJsonItem"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PriceListJsonItems:
    return [item for item in data if item is not None]
