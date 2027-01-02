"""Generated from Smithy shape ``com.amazonaws.kendra#BatchGetDocumentStatusResponseError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.data_source_id
    import capo_kendra.types.document_id
    import capo_kendra.types.error_code
    import capo_kendra.types.error_message


class BatchGetDocumentStatusResponseError(TypedDict, closed=True):
    document_id: NotRequired["capo_kendra.types.document_id.DocumentId"]
    """<p>The identifier of the document whose status could not be retrieved.</p>"""
    data_source_id: NotRequired["capo_kendra.types.data_source_id.DataSourceId"]
    """<p> The identifier of the data source connector that the failed document belongs to. </p>"""
    error_code: NotRequired["capo_kendra.types.error_code.ErrorCode"]
    """<p>Indicates the source of the error.</p>"""
    error_message: NotRequired["capo_kendra.types.error_message.ErrorMessage"]
    """<p>States that the API could not get the status of a document. This could be because the request is not valid or there is a system error.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BatchGetDocumentStatusResponseError:
    out: BatchGetDocumentStatusResponseError = {}  # type: ignore[typeddict-item]
    if data.get("DocumentId") is not None:
        out["document_id"] = data["DocumentId"]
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
