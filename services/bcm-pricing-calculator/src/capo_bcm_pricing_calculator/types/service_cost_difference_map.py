"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#ServiceCostDifferenceMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.cost_difference

ServiceCostDifferenceMap: TypeAlias = dict[
    "str", "capo_bcm_pricing_calculator.types.cost_difference.CostDifference"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ServiceCostDifferenceMap:
    out: ServiceCostDifferenceMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_bcm_pricing_calculator.types.cost_difference

        out[key] = (
            capo_bcm_pricing_calculator.types.cost_difference._deserialize_aws_json_1_0(
                value
            )
        )
    return out
