"""Generated from Smithy shape ``com.amazonaws.invoicing#DiscountsBreakdownAmountList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_invoicing.types.discounts_breakdown_amount

DiscountsBreakdownAmountList: TypeAlias = list[
    "capo_invoicing.types.discounts_breakdown_amount.DiscountsBreakdownAmount"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> DiscountsBreakdownAmountList:
    import capo_invoicing.types.discounts_breakdown_amount

    out: DiscountsBreakdownAmountList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_invoicing.types.discounts_breakdown_amount._deserialize_aws_json_1_0(
                item
            )
        )
    return out
