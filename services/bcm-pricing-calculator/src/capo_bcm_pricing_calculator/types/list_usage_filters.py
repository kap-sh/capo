"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#ListUsageFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.list_usage_filter

ListUsageFilters: TypeAlias = list[
    "capo_bcm_pricing_calculator.types.list_usage_filter.ListUsageFilter"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListUsageFilters) -> list:
    import capo_bcm_pricing_calculator.types.list_usage_filter

    out: list = []
    for item in value:
        out.append(
            capo_bcm_pricing_calculator.types.list_usage_filter._serialize_aws_json_1_0(
                item
            )
        )
    return out
