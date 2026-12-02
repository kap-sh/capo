"""Generated from Smithy shape ``com.amazonaws.kafka#AssessmentInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__map_of__string
    import capo_kafka.types.__string_max2048
    import capo_kafka.types.__timestamp_iso8601
    import capo_kafka.types.assessment_status
    import capo_kafka.types.assessment_type


class AssessmentInfo(TypedDict, closed=True):
    assessment_arn: NotRequired["capo_kafka.types.__string_max2048.__stringMax2048"]
    """<p>The Amazon Resource Name (ARN) of the assessment.</p>"""
    assessment_type: NotRequired["capo_kafka.types.assessment_type.AssessmentType"]
    """<p>The type of assessment.</p>"""
    cluster_arn: NotRequired["capo_kafka.types.__string_max2048.__stringMax2048"]
    """<p>The Amazon Resource Name (ARN) of the cluster that was assessed.</p>"""
    creation_time: NotRequired[
        "capo_kafka.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """<p>The time when the assessment was created.</p>"""
    status: NotRequired["capo_kafka.types.assessment_status.AssessmentStatus"]
    """<p>The current status of the assessment.</p>"""
    tags: NotRequired["capo_kafka.types.__map_of__string.__mapOf__string"]
    """<p>The tags attached to the assessment.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: AssessmentInfo) -> dict:
    out: dict = {}
    if "assessment_arn" in value:
        out["assessmentArn"] = value["assessment_arn"]
    if "assessment_type" in value:
        import capo_kafka.types.assessment_type

        out["assessmentType"] = capo_kafka.types.assessment_type.serialize_json(
            value["assessment_type"]
        )
    if "cluster_arn" in value:
        out["clusterArn"] = value["cluster_arn"]
    if "creation_time" in value:
        import capo_kafka.types.__timestamp_iso8601

        out["creationTime"] = capo_kafka.types.__timestamp_iso8601.serialize_json(
            value["creation_time"]
        )
    if "status" in value:
        import capo_kafka.types.assessment_status

        out["status"] = capo_kafka.types.assessment_status.serialize_json(
            value["status"]
        )
    if "tags" in value:
        import capo_kafka.types.__map_of__string

        out["tags"] = capo_kafka.types.__map_of__string.serialize_json(value["tags"])
    return out


def deserialize_json(data: dict) -> AssessmentInfo:
    out: AssessmentInfo = {}  # type: ignore[typeddict-item]
    if data.get("assessmentArn") is not None:
        out["assessment_arn"] = data["assessmentArn"]
    if data.get("assessmentType") is not None:
        import capo_kafka.types.assessment_type

        out["assessment_type"] = capo_kafka.types.assessment_type.deserialize_json(
            data["assessmentType"]
        )
    if data.get("clusterArn") is not None:
        out["cluster_arn"] = data["clusterArn"]
    if data.get("creationTime") is not None:
        import capo_kafka.types.__timestamp_iso8601

        out["creation_time"] = capo_kafka.types.__timestamp_iso8601.deserialize_json(
            data["creationTime"]
        )
    if data.get("status") is not None:
        import capo_kafka.types.assessment_status

        out["status"] = capo_kafka.types.assessment_status.deserialize_json(
            data["status"]
        )
    if data.get("tags") is not None:
        import capo_kafka.types.__map_of__string

        out["tags"] = capo_kafka.types.__map_of__string.deserialize_json(data["tags"])
    return out
