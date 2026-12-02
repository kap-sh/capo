"""Generated from Smithy shape ``com.amazonaws.kafka#DescribeAssessmentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__map_of__string
    import capo_kafka.types.__string
    import capo_kafka.types.__string_max2048
    import capo_kafka.types.__timestamp_iso8601
    import capo_kafka.types.assessment_parameters
    import capo_kafka.types.assessment_status
    import capo_kafka.types.assessment_summary
    import capo_kafka.types.assessment_type


class DescribeAssessmentResponse(TypedDict, closed=True):
    assessment_arn: NotRequired["capo_kafka.types.__string_max2048.__stringMax2048"]
    """<p>The Amazon Resource Name (ARN) of the assessment.</p>"""
    assessment_parameters: NotRequired[
        "capo_kafka.types.assessment_parameters.AssessmentParameters"
    ]
    """<p>The parameters that were provided when creating the assessment.</p>"""
    assessment_type: NotRequired["capo_kafka.types.assessment_type.AssessmentType"]
    """<p>The type of assessment.</p>"""
    cluster_arn: NotRequired["capo_kafka.types.__string_max2048.__stringMax2048"]
    """<p>The Amazon Resource Name (ARN) of the cluster that was assessed.</p>"""
    completion_time: NotRequired[
        "capo_kafka.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """<p>The time when the assessment completed. Present only when status is COMPLETE or FAILED.</p>"""
    creation_time: NotRequired[
        "capo_kafka.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """<p>The time when the assessment was created.</p>"""
    status: NotRequired["capo_kafka.types.assessment_status.AssessmentStatus"]
    """<p>The current status of the assessment.</p>"""
    status_message: NotRequired["capo_kafka.types.__string.__string"]
    """<p>Additional information about the current status. Present when status is FAILED.</p>"""
    summary: NotRequired["capo_kafka.types.assessment_summary.AssessmentSummary"]
    """<p>Summary of findings by category and severity. Present only when status is COMPLETE.</p>"""
    tags: NotRequired["capo_kafka.types.__map_of__string.__mapOf__string"]
    """<p>The tags attached to the assessment.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeAssessmentResponse) -> dict:
    out: dict = {}
    if "assessment_arn" in value:
        out["assessmentArn"] = value["assessment_arn"]
    if "assessment_parameters" in value:
        import capo_kafka.types.assessment_parameters

        out["assessmentParameters"] = (
            capo_kafka.types.assessment_parameters.serialize_json(
                value["assessment_parameters"]
            )
        )
    if "assessment_type" in value:
        import capo_kafka.types.assessment_type

        out["assessmentType"] = capo_kafka.types.assessment_type.serialize_json(
            value["assessment_type"]
        )
    if "cluster_arn" in value:
        out["clusterArn"] = value["cluster_arn"]
    if "completion_time" in value:
        import capo_kafka.types.__timestamp_iso8601

        out["completionTime"] = capo_kafka.types.__timestamp_iso8601.serialize_json(
            value["completion_time"]
        )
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
    if "status_message" in value:
        out["statusMessage"] = value["status_message"]
    if "summary" in value:
        import capo_kafka.types.assessment_summary

        out["summary"] = capo_kafka.types.assessment_summary.serialize_json(
            value["summary"]
        )
    if "tags" in value:
        import capo_kafka.types.__map_of__string

        out["tags"] = capo_kafka.types.__map_of__string.serialize_json(value["tags"])
    return out


def deserialize_json(data: dict) -> DescribeAssessmentResponse:
    out: DescribeAssessmentResponse = {}  # type: ignore[typeddict-item]
    if data.get("assessmentArn") is not None:
        out["assessment_arn"] = data["assessmentArn"]
    if data.get("assessmentParameters") is not None:
        import capo_kafka.types.assessment_parameters

        out["assessment_parameters"] = (
            capo_kafka.types.assessment_parameters.deserialize_json(
                data["assessmentParameters"]
            )
        )
    if data.get("assessmentType") is not None:
        import capo_kafka.types.assessment_type

        out["assessment_type"] = capo_kafka.types.assessment_type.deserialize_json(
            data["assessmentType"]
        )
    if data.get("clusterArn") is not None:
        out["cluster_arn"] = data["clusterArn"]
    if data.get("completionTime") is not None:
        import capo_kafka.types.__timestamp_iso8601

        out["completion_time"] = capo_kafka.types.__timestamp_iso8601.deserialize_json(
            data["completionTime"]
        )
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
    if data.get("statusMessage") is not None:
        out["status_message"] = data["statusMessage"]
    if data.get("summary") is not None:
        import capo_kafka.types.assessment_summary

        out["summary"] = capo_kafka.types.assessment_summary.deserialize_json(
            data["summary"]
        )
    if data.get("tags") is not None:
        import capo_kafka.types.__map_of__string

        out["tags"] = capo_kafka.types.__map_of__string.deserialize_json(data["tags"])
    return out
