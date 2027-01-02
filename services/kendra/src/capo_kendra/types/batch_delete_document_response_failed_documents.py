"""Generated from Smithy shape ``com.amazonaws.kendra#BatchDeleteDocumentResponseFailedDocuments``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.batch_delete_document_response_failed_document

BatchDeleteDocumentResponseFailedDocuments: TypeAlias = list[
    "capo_kendra.types.batch_delete_document_response_failed_document.BatchDeleteDocumentResponseFailedDocument"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> BatchDeleteDocumentResponseFailedDocuments:
    import capo_kendra.types.batch_delete_document_response_failed_document

    out: BatchDeleteDocumentResponseFailedDocuments = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kendra.types.batch_delete_document_response_failed_document._deserialize_aws_json_1_1(
                item
            )
        )
    return out
