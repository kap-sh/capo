"""Generated from Smithy shape ``com.amazonaws.kendra#Status``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.document_id
    import capo_kendra.types.document_status
    import capo_kendra.types.string


class Status(TypedDict, closed=True):
    document_id: NotRequired["capo_kendra.types.document_id.DocumentId"]
    """<p>The identifier of the document.</p>"""
    document_status: NotRequired["capo_kendra.types.document_status.DocumentStatus"]
    """<p>The current status of a document.</p> <p>If the document was submitted for deletion, the status is <code>NOT_FOUND</code> after the document is deleted.</p>"""
    failure_code: NotRequired["capo_kendra.types.string.String"]
    """<p>Indicates the source of the error.</p>"""
    failure_reason: NotRequired["capo_kendra.types.string.String"]
    """<p>Provides detailed information about why the document couldn't be indexed. Use this information to correct the error before you resubmit the document for indexing.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Status:
    out: Status = {}  # type: ignore[typeddict-item]
    if data.get("DocumentId") is not None:
        out["document_id"] = data["DocumentId"]
    if data.get("DocumentStatus") is not None:
        import capo_kendra.types.document_status

        out["document_status"] = (
            capo_kendra.types.document_status._deserialize_aws_json_1_1(
                data["DocumentStatus"]
            )
        )
    if data.get("FailureCode") is not None:
        out["failure_code"] = data["FailureCode"]
    if data.get("FailureReason") is not None:
        out["failure_reason"] = data["FailureReason"]
    return out
