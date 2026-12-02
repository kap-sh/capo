"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#GetUsageLinesEstimatedCostErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.get_usage_lines_estimated_cost_error

GetUsageLinesEstimatedCostErrors: TypeAlias = list[
    "capo_bcm_pricing_calculator.types.get_usage_lines_estimated_cost_error.GetUsageLinesEstimatedCostError"
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: GetUsageLinesEstimatedCostErrors) -> list:
    import capo_bcm_pricing_calculator.types.get_usage_lines_estimated_cost_error

    out: list = []
    for item in value:
        out.append(
            capo_bcm_pricing_calculator.types.get_usage_lines_estimated_cost_error.serialize_aws_json_1_0(
                item
            )
        )
    return out


def deserialize_aws_json_1_0(data: list) -> GetUsageLinesEstimatedCostErrors:
    import capo_bcm_pricing_calculator.types.get_usage_lines_estimated_cost_error

    out: GetUsageLinesEstimatedCostErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bcm_pricing_calculator.types.get_usage_lines_estimated_cost_error.deserialize_aws_json_1_0(
                item
            )
        )
    return out
