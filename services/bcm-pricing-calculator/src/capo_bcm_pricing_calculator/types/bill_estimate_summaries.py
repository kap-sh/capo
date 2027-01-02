"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#BillEstimateSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.bill_estimate_summary

BillEstimateSummaries: TypeAlias = list[
    "capo_bcm_pricing_calculator.types.bill_estimate_summary.BillEstimateSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> BillEstimateSummaries:
    import capo_bcm_pricing_calculator.types.bill_estimate_summary

    out: BillEstimateSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bcm_pricing_calculator.types.bill_estimate_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out
