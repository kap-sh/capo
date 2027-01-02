"""Generated from Smithy shape ``com.amazonaws.qbusiness#BatchPutDocumentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.failed_documents


class BatchPutDocumentResponse(TypedDict, closed=True):
    failed_documents: NotRequired[
        "capo_qbusiness.types.failed_documents.FailedDocuments"
    ]
    """<p> A list of documents that were not added to the Amazon Q Business index because the document failed a validation check. Each document contains an error message that indicates why the document couldn't be added to the index. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchPutDocumentResponse:
    out: BatchPutDocumentResponse = {}  # type: ignore[typeddict-item]
    if data.get("failedDocuments") is not None:
        import capo_qbusiness.types.failed_documents

        out["failed_documents"] = (
            capo_qbusiness.types.failed_documents._deserialize_json(
                data["failedDocuments"]
            )
        )
    return out
