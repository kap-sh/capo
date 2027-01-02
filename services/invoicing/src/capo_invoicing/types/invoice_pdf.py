"""Generated from Smithy shape ``com.amazonaws.invoicing#InvoicePDF``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_invoicing.types.string_without_new_line
    import capo_invoicing.types.supplemental_documents


class InvoicePDF(TypedDict, closed=True):
    invoice_id: NotRequired[
        "capo_invoicing.types.string_without_new_line.StringWithoutNewLine"
    ]
    """<p> Your unique invoice ID. </p>"""
    document_url: NotRequired[
        "capo_invoicing.types.string_without_new_line.StringWithoutNewLine"
    ]
    """<p>The pre-signed URL to download the invoice document. </p>"""
    document_url_expiration_date: NotRequired["datetime.datetime"]
    """<p>The pre-signed URL expiration date of the invoice document.</p>"""
    supplemental_documents: NotRequired[
        "capo_invoicing.types.supplemental_documents.SupplementalDocuments"
    ]
    """<p>List of supplemental documents associated with the invoice.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> InvoicePDF:
    out: InvoicePDF = {}  # type: ignore[typeddict-item]
    if data.get("InvoiceId") is not None:
        out["invoice_id"] = data["InvoiceId"]
    if data.get("DocumentUrl") is not None:
        out["document_url"] = data["DocumentUrl"]
    if data.get("DocumentUrlExpirationDate") is not None:
        import capo_invoicing.types._prelude.timestamp

        out["document_url_expiration_date"] = (
            capo_invoicing.types._prelude.timestamp._deserialize_aws_json_1_0(
                data["DocumentUrlExpirationDate"]
            )
        )
    if data.get("SupplementalDocuments") is not None:
        import capo_invoicing.types.supplemental_documents

        out["supplemental_documents"] = (
            capo_invoicing.types.supplemental_documents._deserialize_aws_json_1_0(
                data["SupplementalDocuments"]
            )
        )
    return out
