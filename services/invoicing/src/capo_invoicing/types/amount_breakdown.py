"""Generated from Smithy shape ``com.amazonaws.invoicing#AmountBreakdown``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_invoicing.types.basic_string
    import capo_invoicing.types.discounts_breakdown
    import capo_invoicing.types.fees_breakdown
    import capo_invoicing.types.taxes_breakdown


class AmountBreakdown(TypedDict, closed=True):
    sub_total_amount: NotRequired["capo_invoicing.types.basic_string.BasicString"]
    """<p> The total of a set of the breakdown. </p>"""
    discounts: NotRequired[
        "capo_invoicing.types.discounts_breakdown.DiscountsBreakdown"
    ]
    """<p> The discounted amount. </p>"""
    taxes: NotRequired["capo_invoicing.types.taxes_breakdown.TaxesBreakdown"]
    """<p> The tax amount. </p>"""
    fees: NotRequired["capo_invoicing.types.fees_breakdown.FeesBreakdown"]
    """<p> The fee amount. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> AmountBreakdown:
    out: AmountBreakdown = {}  # type: ignore[typeddict-item]
    if data.get("SubTotalAmount") is not None:
        out["sub_total_amount"] = data["SubTotalAmount"]
    if data.get("Discounts") is not None:
        import capo_invoicing.types.discounts_breakdown

        out["discounts"] = (
            capo_invoicing.types.discounts_breakdown._deserialize_aws_json_1_0(
                data["Discounts"]
            )
        )
    if data.get("Taxes") is not None:
        import capo_invoicing.types.taxes_breakdown

        out["taxes"] = capo_invoicing.types.taxes_breakdown._deserialize_aws_json_1_0(
            data["Taxes"]
        )
    if data.get("Fees") is not None:
        import capo_invoicing.types.fees_breakdown

        out["fees"] = capo_invoicing.types.fees_breakdown._deserialize_aws_json_1_0(
            data["Fees"]
        )
    return out
