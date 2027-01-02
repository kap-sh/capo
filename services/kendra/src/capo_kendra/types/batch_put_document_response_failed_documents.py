"""Generated from Smithy shape ``com.amazonaws.kendra#BatchPutDocumentResponseFailedDocuments``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.batch_put_document_response_failed_document

BatchPutDocumentResponseFailedDocuments: TypeAlias = list[
    "capo_kendra.types.batch_put_document_response_failed_document.BatchPutDocumentResponseFailedDocument"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> BatchPutDocumentResponseFailedDocuments:
    import capo_kendra.types.batch_put_document_response_failed_document

    out: BatchPutDocumentResponseFailedDocuments = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kendra.types.batch_put_document_response_failed_document._deserialize_aws_json_1_1(
                item
            )
        )
    return out
