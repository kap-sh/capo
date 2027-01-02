"""Generated from Smithy shape ``com.amazonaws.invoicing#FeesBreakdownAmountList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_invoicing.types.fees_breakdown_amount

FeesBreakdownAmountList: TypeAlias = list[
    "capo_invoicing.types.fees_breakdown_amount.FeesBreakdownAmount"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> FeesBreakdownAmountList:
    import capo_invoicing.types.fees_breakdown_amount

    out: FeesBreakdownAmountList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_invoicing.types.fees_breakdown_amount._deserialize_aws_json_1_0(item)
        )
    return out
