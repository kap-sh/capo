"""Generated from Smithy shape ``com.amazonaws.invoicing#ListInvoiceUnitsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_invoicing.types.invoice_units
    import capo_invoicing.types.next_token_string


class ListInvoiceUnitsResponse(TypedDict, closed=True):
    invoice_units: NotRequired["capo_invoicing.types.invoice_units.InvoiceUnits"]
    """<p> An invoice unit is a set of mutually exclusive accounts that correspond to your business entity. </p>"""
    next_token: NotRequired["capo_invoicing.types.next_token_string.NextTokenString"]
    """<p>The next token used to indicate where the returned list should start from. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListInvoiceUnitsResponse:
    out: ListInvoiceUnitsResponse = {}  # type: ignore[typeddict-item]
    if data.get("InvoiceUnits") is not None:
        import capo_invoicing.types.invoice_units

        out["invoice_units"] = (
            capo_invoicing.types.invoice_units._deserialize_aws_json_1_0(
                data["InvoiceUnits"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
