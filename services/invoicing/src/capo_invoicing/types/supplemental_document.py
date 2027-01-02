"""Generated from Smithy shape ``com.amazonaws.invoicing#SupplementalDocument``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_invoicing.types.string_without_new_line
    import capo_invoicing.types.supplemental_document_type


class SupplementalDocument(TypedDict, closed=True):
    document_type: NotRequired[
        "capo_invoicing.types.supplemental_document_type.SupplementalDocumentType"
    ]
    """<p>The type of supplemental document.</p>"""
    document_id: NotRequired[
        "capo_invoicing.types.string_without_new_line.StringWithoutNewLine"
    ]
    """<p>The ID of the supplemental document.</p>"""
    document_url: NotRequired[
        "capo_invoicing.types.string_without_new_line.StringWithoutNewLine"
    ]
    """<p>The pre-signed URL to download invoice supplemental document.</p>"""
    document_url_expiration_date: NotRequired["datetime.datetime"]
    """<p>The pre-signed URL expiration date of invoice supplemental document.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> SupplementalDocument:
    out: SupplementalDocument = {}  # type: ignore[typeddict-item]
    if data.get("DocumentType") is not None:
        import capo_invoicing.types.supplemental_document_type

        out["document_type"] = (
            capo_invoicing.types.supplemental_document_type._deserialize_aws_json_1_0(
                data["DocumentType"]
            )
        )
    if data.get("DocumentId") is not None:
        out["document_id"] = data["DocumentId"]
    if data.get("DocumentUrl") is not None:
        out["document_url"] = data["DocumentUrl"]
    if data.get("DocumentUrlExpirationDate") is not None:
        import capo_invoicing.types._prelude.timestamp

        out["document_url_expiration_date"] = (
            capo_invoicing.types._prelude.timestamp._deserialize_aws_json_1_0(
                data["DocumentUrlExpirationDate"]
            )
        )
    return out
