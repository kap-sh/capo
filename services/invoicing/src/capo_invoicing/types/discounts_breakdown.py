"""Generated from Smithy shape ``com.amazonaws.invoicing#DiscountsBreakdown``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_invoicing.types.basic_string
    import capo_invoicing.types.discounts_breakdown_amount_list


class DiscountsBreakdown(TypedDict, closed=True):
    breakdown: NotRequired[
        "capo_invoicing.types.discounts_breakdown_amount_list.DiscountsBreakdownAmountList"
    ]
    """<p>The list of discounts information. </p>"""
    total_amount: NotRequired["capo_invoicing.types.basic_string.BasicString"]
    """<p> The discount's total amount. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DiscountsBreakdown:
    out: DiscountsBreakdown = {}  # type: ignore[typeddict-item]
    if data.get("Breakdown") is not None:
        import capo_invoicing.types.discounts_breakdown_amount_list

        out["breakdown"] = (
            capo_invoicing.types.discounts_breakdown_amount_list._deserialize_aws_json_1_0(
                data["Breakdown"]
            )
        )
    if data.get("TotalAmount") is not None:
        out["total_amount"] = data["TotalAmount"]
    return out
