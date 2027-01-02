"""Generated from Smithy shape ``com.amazonaws.sagemaker#AIRecommendationDeploymentS3ChannelList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.ai_recommendation_deployment_s3_channel

AIRecommendationDeploymentS3ChannelList: TypeAlias = list[
    "capo_sagemaker.types.ai_recommendation_deployment_s3_channel.AIRecommendationDeploymentS3Channel"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AIRecommendationDeploymentS3ChannelList:
    import capo_sagemaker.types.ai_recommendation_deployment_s3_channel

    out: AIRecommendationDeploymentS3ChannelList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.ai_recommendation_deployment_s3_channel._deserialize_aws_json_1_1(
                item
            )
        )
    return out
