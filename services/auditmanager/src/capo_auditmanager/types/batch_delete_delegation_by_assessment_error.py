"""Generated from Smithy shape ``com.amazonaws.auditmanager#BatchDeleteDelegationByAssessmentError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auditmanager.types.error_code
    import capo_auditmanager.types.error_message
    import capo_auditmanager.types.uuid


class BatchDeleteDelegationByAssessmentError(TypedDict, closed=True):
    delegation_id: NotRequired["capo_auditmanager.types.uuid.UUID"]
    """<p> The identifier for the delegation. </p>"""
    error_code: NotRequired["capo_auditmanager.types.error_code.ErrorCode"]
    """<p> The error code that the <code>BatchDeleteDelegationByAssessment</code> API returned. </p>"""
    error_message: NotRequired["capo_auditmanager.types.error_message.ErrorMessage"]
    """<p> The error message that the <code>BatchDeleteDelegationByAssessment</code> API returned. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchDeleteDelegationByAssessmentError:
    out: BatchDeleteDelegationByAssessmentError = {}  # type: ignore[typeddict-item]
    if data.get("delegationId") is not None:
        out["delegation_id"] = data["delegationId"]
    if data.get("errorCode") is not None:
        out["error_code"] = data["errorCode"]
    if data.get("errorMessage") is not None:
        out["error_message"] = data["errorMessage"]
    return out
