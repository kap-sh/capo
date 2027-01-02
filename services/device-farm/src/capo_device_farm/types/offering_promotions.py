"""Generated from Smithy shape ``com.amazonaws.devicefarm#OfferingPromotions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_device_farm.types.offering_promotion

OfferingPromotions: TypeAlias = list[
    "capo_device_farm.types.offering_promotion.OfferingPromotion"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> OfferingPromotions:
    import capo_device_farm.types.offering_promotion

    out: OfferingPromotions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_device_farm.types.offering_promotion._deserialize_aws_json_1_1(item)
        )
    return out
