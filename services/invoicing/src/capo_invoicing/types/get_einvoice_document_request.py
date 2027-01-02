"""Generated from Smithy shape ``com.amazonaws.invoicing#GetEinvoiceDocumentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_invoicing.types.document_format
    import capo_invoicing.types.einvoice_id_string


class GetEinvoiceDocumentRequest(TypedDict, closed=True):
    einvoice_id: "capo_invoicing.types.einvoice_id_string.EinvoiceIdString"
    """<p>The ID of the e-invoice to get the document for.</p>"""
    document_format: "capo_invoicing.types.document_format.DocumentFormat"
    """<p>The standard format to return the e-invoice document in.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GetEinvoiceDocumentRequest) -> dict:
    out: dict = {}
    out["EinvoiceId"] = value["einvoice_id"]
    import capo_invoicing.types.document_format

    out["DocumentFormat"] = (
        capo_invoicing.types.document_format._serialize_aws_json_1_0(
            value["document_format"]
        )
    )
    return out
