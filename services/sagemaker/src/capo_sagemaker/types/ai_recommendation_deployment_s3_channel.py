"""Generated from Smithy shape ``com.amazonaws.sagemaker#AIRecommendationDeploymentS3Channel``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.ai_channel_name
    import capo_sagemaker.types.s3_uri


class AIRecommendationDeploymentS3Channel(TypedDict, closed=True):
    channel_name: NotRequired["capo_sagemaker.types.ai_channel_name.AIChannelName"]
    """<p>A custom name for this Amazon S3 data channel.</p>"""
    uri: NotRequired["capo_sagemaker.types.s3_uri.S3Uri"]
    """<p>The Amazon S3 URI of the data for this channel.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AIRecommendationDeploymentS3Channel:
    out: AIRecommendationDeploymentS3Channel = {}  # type: ignore[typeddict-item]
    if data.get("ChannelName") is not None:
        out["channel_name"] = data["ChannelName"]
    if data.get("Uri") is not None:
        out["uri"] = data["Uri"]
    return out
