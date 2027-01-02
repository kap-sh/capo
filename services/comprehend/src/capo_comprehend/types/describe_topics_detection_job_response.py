"""Generated from Smithy shape ``com.amazonaws.comprehend#DescribeTopicsDetectionJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_comprehend.types.topics_detection_job_properties


class DescribeTopicsDetectionJobResponse(TypedDict, closed=True):
    topics_detection_job_properties: NotRequired[
        "capo_comprehend.types.topics_detection_job_properties.TopicsDetectionJobProperties"
    ]
    """<p>The list of properties for the requested job.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeTopicsDetectionJobResponse:
    out: DescribeTopicsDetectionJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("TopicsDetectionJobProperties") is not None:
        import capo_comprehend.types.topics_detection_job_properties

        out["topics_detection_job_properties"] = (
            capo_comprehend.types.topics_detection_job_properties._deserialize_aws_json_1_1(
                data["TopicsDetectionJobProperties"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeTopicsDetectionJobResponse:
    out: DescribeTopicsDetectionJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("TopicsDetectionJobProperties") is not None:
        import capo_comprehend.types.topics_detection_job_properties

        out["topics_detection_job_properties"] = (
            capo_comprehend.types.topics_detection_job_properties._deserialize_cbor(
                data["TopicsDetectionJobProperties"]
            )
        )
    return out
