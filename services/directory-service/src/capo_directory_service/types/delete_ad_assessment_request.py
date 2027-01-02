"""Generated from Smithy shape ``com.amazonaws.directoryservice#DeleteADAssessmentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_directory_service.types.assessment_id


class DeleteADAssessmentRequest(TypedDict, closed=True):
    assessment_id: "capo_directory_service.types.assessment_id.AssessmentId"
    """<p>The unique identifier of the directory assessment to delete.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteADAssessmentRequest) -> dict:
    out: dict = {}
    out["AssessmentId"] = value["assessment_id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeleteADAssessmentRequest) -> dict:
    out: dict = {}
    out["AssessmentId"] = value["assessment_id"]
    return out
