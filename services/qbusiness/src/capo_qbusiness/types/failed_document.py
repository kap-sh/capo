"""Generated from Smithy shape ``com.amazonaws.qbusiness#FailedDocument``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.data_source_id
    import capo_qbusiness.types.document_id
    import capo_qbusiness.types.error_detail


class FailedDocument(TypedDict, closed=True):
    id: NotRequired["capo_qbusiness.types.document_id.DocumentId"]
    """<p>The identifier of the document that couldn't be removed from the Amazon Q Business index.</p>"""
    error: NotRequired["capo_qbusiness.types.error_detail.ErrorDetail"]
    """<p>An explanation for why the document couldn't be removed from the index.</p>"""
    data_source_id: NotRequired["capo_qbusiness.types.data_source_id.DataSourceId"]
    """<p>The identifier of the Amazon Q Business data source connector that contains the failed document.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FailedDocument:
    out: FailedDocument = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("error") is not None:
        import capo_qbusiness.types.error_detail

        out["error"] = capo_qbusiness.types.error_detail._deserialize_json(
            data["error"]
        )
    if data.get("dataSourceId") is not None:
        out["data_source_id"] = data["dataSourceId"]
    return out
