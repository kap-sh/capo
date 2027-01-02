"""Generated from Smithy shape ``com.amazonaws.invoicing#InvoiceCurrencyAmount``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_invoicing.types.amount_breakdown
    import capo_invoicing.types.basic_string
    import capo_invoicing.types.currency_code
    import capo_invoicing.types.currency_exchange_details


class InvoiceCurrencyAmount(TypedDict, closed=True):
    total_amount: NotRequired["capo_invoicing.types.basic_string.BasicString"]
    """<p> The invoice currency amount. </p>"""
    total_amount_before_tax: NotRequired[
        "capo_invoicing.types.basic_string.BasicString"
    ]
    """<p> Details about the invoice total amount before tax. </p>"""
    currency_code: NotRequired["capo_invoicing.types.currency_code.CurrencyCode"]
    """<p>The currency dominion of the invoice document.</p>"""
    amount_breakdown: NotRequired[
        "capo_invoicing.types.amount_breakdown.AmountBreakdown"
    ]
    """<p> Details about the invoice currency amount. </p>"""
    currency_exchange_details: NotRequired[
        "capo_invoicing.types.currency_exchange_details.CurrencyExchangeDetails"
    ]
    """<p> The details of currency exchange. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> InvoiceCurrencyAmount:
    out: InvoiceCurrencyAmount = {}  # type: ignore[typeddict-item]
    if data.get("TotalAmount") is not None:
        out["total_amount"] = data["TotalAmount"]
    if data.get("TotalAmountBeforeTax") is not None:
        out["total_amount_before_tax"] = data["TotalAmountBeforeTax"]
    if data.get("CurrencyCode") is not None:
        out["currency_code"] = data["CurrencyCode"]
    if data.get("AmountBreakdown") is not None:
        import capo_invoicing.types.amount_breakdown

        out["amount_breakdown"] = (
            capo_invoicing.types.amount_breakdown._deserialize_aws_json_1_0(
                data["AmountBreakdown"]
            )
        )
    if data.get("CurrencyExchangeDetails") is not None:
        import capo_invoicing.types.currency_exchange_details

        out["currency_exchange_details"] = (
            capo_invoicing.types.currency_exchange_details._deserialize_aws_json_1_0(
                data["CurrencyExchangeDetails"]
            )
        )
    return out
