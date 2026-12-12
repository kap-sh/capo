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
def serialize_aws_json_1_0(value: GetEinvoiceDocumentRequest) -> dict:
    out: dict = {}
    out["EinvoiceId"] = value["einvoice_id"]
    import capo_invoicing.types.document_format

    out["DocumentFormat"] = capo_invoicing.types.document_format.serialize_aws_json_1_0(
        value["document_format"]
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> GetEinvoiceDocumentRequest:
    out: GetEinvoiceDocumentRequest = {}  # type: ignore[typeddict-item]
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
    return out
