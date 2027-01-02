"""Generated from Smithy shape ``com.amazonaws.comprehend#ListTopicsDetectionJobsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_comprehend.types.string
    import capo_comprehend.types.topics_detection_job_properties_list


class ListTopicsDetectionJobsResponse(TypedDict, closed=True):
    topics_detection_job_properties_list: NotRequired[
        "capo_comprehend.types.topics_detection_job_properties_list.TopicsDetectionJobPropertiesList"
    ]
    """<p>A list containing the properties of each job that is returned.</p>"""
    next_token: NotRequired["capo_comprehend.types.string.String"]
    """<p>Identifies the next page of results to return.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListTopicsDetectionJobsResponse:
    out: ListTopicsDetectionJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("TopicsDetectionJobPropertiesList") is not None:
        import capo_comprehend.types.topics_detection_job_properties_list

        out["topics_detection_job_properties_list"] = (
            capo_comprehend.types.topics_detection_job_properties_list._deserialize_aws_json_1_1(
                data["TopicsDetectionJobPropertiesList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListTopicsDetectionJobsResponse:
    out: ListTopicsDetectionJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("TopicsDetectionJobPropertiesList") is not None:
        import capo_comprehend.types.topics_detection_job_properties_list

        out["topics_detection_job_properties_list"] = (
            capo_comprehend.types.topics_detection_job_properties_list._deserialize_cbor(
                data["TopicsDetectionJobPropertiesList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
