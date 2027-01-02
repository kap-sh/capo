"""Generated from Smithy shape ``com.amazonaws.invoicing#GetInvoicePDFResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_invoicing.types.invoice_pdf


class GetInvoicePDFResponse(TypedDict, closed=True):
    invoice_pdf: NotRequired["capo_invoicing.types.invoice_pdf.InvoicePDF"]
    """<p> The invoice document and supplemental documents associated with the invoice. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> GetInvoicePDFResponse:
    out: GetInvoicePDFResponse = {}  # type: ignore[typeddict-item]
    if data.get("InvoicePDF") is not None:
        import capo_invoicing.types.invoice_pdf

        out["invoice_pdf"] = capo_invoicing.types.invoice_pdf._deserialize_aws_json_1_0(
            data["InvoicePDF"]
        )
    return out
