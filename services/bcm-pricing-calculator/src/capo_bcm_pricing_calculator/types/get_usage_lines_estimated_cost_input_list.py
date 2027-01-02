"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#GetUsageLinesEstimatedCostInputList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.get_usage_lines_estimated_cost_input

GetUsageLinesEstimatedCostInputList: TypeAlias = list[
    "capo_bcm_pricing_calculator.types.get_usage_lines_estimated_cost_input.GetUsageLinesEstimatedCostInput"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GetUsageLinesEstimatedCostInputList) -> list:
    import capo_bcm_pricing_calculator.types.get_usage_lines_estimated_cost_input

    out: list = []
    for item in value:
        out.append(
            capo_bcm_pricing_calculator.types.get_usage_lines_estimated_cost_input._serialize_aws_json_1_0(
                item
            )
        )
    return out
