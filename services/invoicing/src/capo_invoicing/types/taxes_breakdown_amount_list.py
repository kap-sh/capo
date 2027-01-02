"""Generated from Smithy shape ``com.amazonaws.invoicing#TaxesBreakdownAmountList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_invoicing.types.taxes_breakdown_amount

TaxesBreakdownAmountList: TypeAlias = list[
    "capo_invoicing.types.taxes_breakdown_amount.TaxesBreakdownAmount"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> TaxesBreakdownAmountList:
    import capo_invoicing.types.taxes_breakdown_amount

    out: TaxesBreakdownAmountList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_invoicing.types.taxes_breakdown_amount._deserialize_aws_json_1_0(item)
        )
    return out
