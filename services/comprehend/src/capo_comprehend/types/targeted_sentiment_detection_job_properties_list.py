"""Generated from Smithy shape ``com.amazonaws.comprehend#TargetedSentimentDetectionJobPropertiesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_comprehend.types.targeted_sentiment_detection_job_properties

TargetedSentimentDetectionJobPropertiesList: TypeAlias = list[
    "capo_comprehend.types.targeted_sentiment_detection_job_properties.TargetedSentimentDetectionJobProperties"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: list,
) -> TargetedSentimentDetectionJobPropertiesList:
    import capo_comprehend.types.targeted_sentiment_detection_job_properties

    out: TargetedSentimentDetectionJobPropertiesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehend.types.targeted_sentiment_detection_job_properties._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> TargetedSentimentDetectionJobPropertiesList:
    import capo_comprehend.types.targeted_sentiment_detection_job_properties

    out: TargetedSentimentDetectionJobPropertiesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehend.types.targeted_sentiment_detection_job_properties._deserialize_cbor(
                item
            )
        )
    return out
