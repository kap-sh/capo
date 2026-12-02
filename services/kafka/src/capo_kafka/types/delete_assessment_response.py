"""Generated from Smithy shape ``com.amazonaws.kafka#DeleteAssessmentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__string_max2048
    import capo_kafka.types.assessment_status


class DeleteAssessmentResponse(TypedDict, closed=True):
    assessment_arn: NotRequired["capo_kafka.types.__string_max2048.__stringMax2048"]
    """<p>The Amazon Resource Name (ARN) of the assessment being deleted.</p>"""
    status: NotRequired["capo_kafka.types.assessment_status.AssessmentStatus"]
    """<p>The current status of the assessment. Will be DELETING.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteAssessmentResponse) -> dict:
    out: dict = {}
    if "assessment_arn" in value:
        out["assessmentArn"] = value["assessment_arn"]
    if "status" in value:
        import capo_kafka.types.assessment_status

        out["status"] = capo_kafka.types.assessment_status.serialize_json(
            value["status"]
        )
    return out


def deserialize_json(data: dict) -> DeleteAssessmentResponse:
    out: DeleteAssessmentResponse = {}  # type: ignore[typeddict-item]
    if data.get("assessmentArn") is not None:
        out["assessment_arn"] = data["assessmentArn"]
    if data.get("status") is not None:
        import capo_kafka.types.assessment_status

        out["status"] = capo_kafka.types.assessment_status.deserialize_json(
            data["status"]
        )
    return out
