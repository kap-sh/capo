"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#ListBillScenariosFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.list_bill_scenarios_filter

ListBillScenariosFilters: TypeAlias = list[
    "capo_bcm_pricing_calculator.types.list_bill_scenarios_filter.ListBillScenariosFilter"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListBillScenariosFilters) -> list:
    import capo_bcm_pricing_calculator.types.list_bill_scenarios_filter

    out: list = []
    for item in value:
        out.append(
            capo_bcm_pricing_calculator.types.list_bill_scenarios_filter._serialize_aws_json_1_0(
                item
            )
        )
    return out
