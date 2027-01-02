"""Generated from Smithy shape ``com.amazonaws.comprehend#DocumentTypeListItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_comprehend.types.document_type
    import capo_comprehend.types.integer


class DocumentTypeListItem(TypedDict, closed=True):
    page: NotRequired["capo_comprehend.types.integer.Integer"]
    """<p>Page number.</p>"""
    type: NotRequired["capo_comprehend.types.document_type.DocumentType"]
    """<p>Document type.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DocumentTypeListItem:
    out: DocumentTypeListItem = {}  # type: ignore[typeddict-item]
    if data.get("Page") is not None:
        out["page"] = data["Page"]
    if data.get("Type") is not None:
        import capo_comprehend.types.document_type

        out["type"] = capo_comprehend.types.document_type._deserialize_aws_json_1_1(
            data["Type"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DocumentTypeListItem:
    out: DocumentTypeListItem = {}  # type: ignore[typeddict-item]
    if data.get("Page") is not None:
        out["page"] = data["Page"]
    if data.get("Type") is not None:
        import capo_comprehend.types.document_type

        out["type"] = capo_comprehend.types.document_type._deserialize_cbor(
            data["Type"]
        )
    return out
