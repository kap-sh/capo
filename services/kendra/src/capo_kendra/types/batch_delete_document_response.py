"""Generated from Smithy shape ``com.amazonaws.kendra#BatchDeleteDocumentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.batch_delete_document_response_failed_documents


class BatchDeleteDocumentResponse(TypedDict, closed=True):
    failed_documents: NotRequired[
        "capo_kendra.types.batch_delete_document_response_failed_documents.BatchDeleteDocumentResponseFailedDocuments"
    ]
    """<p>A list of documents that could not be removed from the index. Each entry contains an error message that indicates why the document couldn't be removed from the index.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BatchDeleteDocumentResponse:
    out: BatchDeleteDocumentResponse = {}  # type: ignore[typeddict-item]
    if data.get("FailedDocuments") is not None:
        import capo_kendra.types.batch_delete_document_response_failed_documents

        out["failed_documents"] = (
            capo_kendra.types.batch_delete_document_response_failed_documents._deserialize_aws_json_1_1(
                data["FailedDocuments"]
            )
        )
    return out
