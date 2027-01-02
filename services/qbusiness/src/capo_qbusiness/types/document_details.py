"""Generated from Smithy shape ``com.amazonaws.qbusiness#DocumentDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.document_id
    import capo_qbusiness.types.document_status
    import capo_qbusiness.types.error_detail
    import capo_qbusiness.types.timestamp


class DocumentDetails(TypedDict, closed=True):
    document_id: NotRequired["capo_qbusiness.types.document_id.DocumentId"]
    """<p>The identifier of the document.</p>"""
    status: NotRequired["capo_qbusiness.types.document_status.DocumentStatus"]
    """<p>The current status of the document.</p>"""
    error: NotRequired["capo_qbusiness.types.error_detail.ErrorDetail"]
    """<p>An error message associated with the document.</p>"""
    created_at: NotRequired["capo_qbusiness.types.timestamp.Timestamp"]
    """<p>The timestamp for when the document was created.</p>"""
    updated_at: NotRequired["capo_qbusiness.types.timestamp.Timestamp"]
    """<p>The timestamp for when the document was last updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DocumentDetails:
    out: DocumentDetails = {}  # type: ignore[typeddict-item]
    if data.get("documentId") is not None:
        out["document_id"] = data["documentId"]
    if data.get("status") is not None:
        import capo_qbusiness.types.document_status

        out["status"] = capo_qbusiness.types.document_status._deserialize_json(
            data["status"]
        )
    if data.get("error") is not None:
        import capo_qbusiness.types.error_detail

        out["error"] = capo_qbusiness.types.error_detail._deserialize_json(
            data["error"]
        )
    if data.get("createdAt") is not None:
        import capo_qbusiness.types.timestamp

        out["created_at"] = capo_qbusiness.types.timestamp._deserialize_json(
            data["createdAt"]
        )
    if data.get("updatedAt") is not None:
        import capo_qbusiness.types.timestamp

        out["updated_at"] = capo_qbusiness.types.timestamp._deserialize_json(
            data["updatedAt"]
        )
    return out
