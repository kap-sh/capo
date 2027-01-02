"""Generated from Smithy shape ``com.amazonaws.comprehend#TopicsDetectionJobPropertiesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_comprehend.types.topics_detection_job_properties

TopicsDetectionJobPropertiesList: TypeAlias = list[
    "capo_comprehend.types.topics_detection_job_properties.TopicsDetectionJobProperties"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TopicsDetectionJobPropertiesList:
    import capo_comprehend.types.topics_detection_job_properties

    out: TopicsDetectionJobPropertiesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehend.types.topics_detection_job_properties._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> TopicsDetectionJobPropertiesList:
    import capo_comprehend.types.topics_detection_job_properties

    out: TopicsDetectionJobPropertiesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehend.types.topics_detection_job_properties._deserialize_cbor(
                item
            )
        )
    return out
