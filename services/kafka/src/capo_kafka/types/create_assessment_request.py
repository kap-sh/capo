"""Generated from Smithy shape ``com.amazonaws.kafka#CreateAssessmentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__map_of__string
    import capo_kafka.types.__string
    import capo_kafka.types.assessment_parameters
    import capo_kafka.types.assessment_type


class CreateAssessmentRequest(TypedDict, closed=True):
    assessment_parameters: NotRequired[
        "capo_kafka.types.assessment_parameters.AssessmentParameters"
    ]
    """<p>Optional type-specific parameters for the assessment.</p>"""
    assessment_type: NotRequired["capo_kafka.types.assessment_type.AssessmentType"]
    """<p>The type of assessment to perform.</p>"""
    cluster_arn: "capo_kafka.types.__string.__string"
    """<p>The Amazon Resource Name (ARN) of the cluster to assess.</p>"""
    tags: NotRequired["capo_kafka.types.__map_of__string.__mapOf__string"]
    """<p>The tags to attach to the assessment.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateAssessmentRequest) -> dict:
    out: dict = {}
    if "assessment_parameters" in value:
        import capo_kafka.types.assessment_parameters

        out["assessmentParameters"] = (
            capo_kafka.types.assessment_parameters._serialize_json(
                value["assessment_parameters"]
            )
        )
    if "assessment_type" in value:
        import capo_kafka.types.assessment_type

        out["assessmentType"] = capo_kafka.types.assessment_type._serialize_json(
            value["assessment_type"]
        )
    if "tags" in value:
        import capo_kafka.types.__map_of__string

        out["tags"] = capo_kafka.types.__map_of__string._serialize_json(value["tags"])
    return out
