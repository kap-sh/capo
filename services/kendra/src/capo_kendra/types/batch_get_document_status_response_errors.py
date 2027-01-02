"""Generated from Smithy shape ``com.amazonaws.kendra#BatchGetDocumentStatusResponseErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.batch_get_document_status_response_error

BatchGetDocumentStatusResponseErrors: TypeAlias = list[
    "capo_kendra.types.batch_get_document_status_response_error.BatchGetDocumentStatusResponseError"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> BatchGetDocumentStatusResponseErrors:
    import capo_kendra.types.batch_get_document_status_response_error

    out: BatchGetDocumentStatusResponseErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kendra.types.batch_get_document_status_response_error._deserialize_aws_json_1_1(
                item
            )
        )
    return out
