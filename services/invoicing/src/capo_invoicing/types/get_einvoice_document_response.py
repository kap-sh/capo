"""Generated from Smithy shape ``com.amazonaws.invoicing#GetEinvoiceDocumentResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_invoicing.types.document_content
    import capo_invoicing.types.document_format
    import capo_invoicing.types.einvoice_id_string


class GetEinvoiceDocumentResponse(TypedDict, closed=True):
    einvoice_id: "capo_invoicing.types.einvoice_id_string.EinvoiceIdString"
    """<p>The ID of the e-invoice that the document was generated for.</p>"""
    document_format: "capo_invoicing.types.document_format.DocumentFormat"
    """<p>The standard format that the document was generated in.</p>"""
    document: "capo_invoicing.types.document_content.DocumentContent"
    """<p>The e-invoice document, as an XML string in the requested format.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: GetEinvoiceDocumentResponse) -> dict:
    out: dict = {}
    out["EinvoiceId"] = value["einvoice_id"]
    import capo_invoicing.types.document_format

    out["DocumentFormat"] = capo_invoicing.types.document_format.serialize_aws_json_1_0(
        value["document_format"]
    )
    out["Document"] = value["document"]
    return out


def deserialize_aws_json_1_0(data: dict) -> GetEinvoiceDocumentResponse:
    out: GetEinvoiceDocumentResponse = {}  # type: ignore[typeddict-item]
    if data.get("EinvoiceId") is not None:
        out["einvoice_id"] = data["EinvoiceId"]
    else:
        out["einvoice_id"] = ""
    if data.get("DocumentFormat") is not None:
        import capo_invoicing.types.document_format

        out["document_format"] = (
            capo_invoicing.types.document_format.deserialize_aws_json_1_0(
                data["DocumentFormat"]
            )
        )
    else:
        import typing

        out["document_format"] = typing.cast(
            "capo_invoicing.types.document_format.DocumentFormat", ""
        )
    if data.get("Document") is not None:
        out["document"] = data["Document"]
    else:
        out["document"] = ""
    return out


def redact_sensitive(value: GetEinvoiceDocumentResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "document" in value:
        out["document"] = "*** Sensitive Data Redacted ***"
    return out
