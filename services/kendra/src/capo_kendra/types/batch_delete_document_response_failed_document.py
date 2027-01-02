"""Generated from Smithy shape ``com.amazonaws.kendra#BatchDeleteDocumentResponseFailedDocument``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.data_source_id
    import capo_kendra.types.document_id
    import capo_kendra.types.error_code
    import capo_kendra.types.error_message


class BatchDeleteDocumentResponseFailedDocument(TypedDict, closed=True):
    id: NotRequired["capo_kendra.types.document_id.DocumentId"]
    """<p>The identifier of the document that couldn't be removed from the index.</p>"""
    data_source_id: NotRequired["capo_kendra.types.data_source_id.DataSourceId"]
    """<p> The identifier of the data source connector that the document belongs to. </p>"""
    error_code: NotRequired["capo_kendra.types.error_code.ErrorCode"]
    """<p>The error code for why the document couldn't be removed from the index.</p>"""
    error_message: NotRequired["capo_kendra.types.error_message.ErrorMessage"]
    """<p>An explanation for why the document couldn't be removed from the index.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BatchDeleteDocumentResponseFailedDocument:
    out: BatchDeleteDocumentResponseFailedDocument = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("DataSourceId") is not None:
        out["data_source_id"] = data["DataSourceId"]
    if data.get("ErrorCode") is not None:
        import capo_kendra.types.error_code

        out["error_code"] = capo_kendra.types.error_code._deserialize_aws_json_1_1(
            data["ErrorCode"]
        )
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    return out
