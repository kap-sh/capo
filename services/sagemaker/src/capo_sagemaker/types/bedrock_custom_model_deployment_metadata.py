"""Generated from Smithy shape ``com.amazonaws.sagemaker#BedrockCustomModelDeploymentMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.string1024


class BedrockCustomModelDeploymentMetadata(TypedDict, closed=True):
    arn: NotRequired["capo_sagemaker.types.string1024.String1024"]
    """<p> The Amazon Resource Name (ARN) for the Amazon Bedrock custom model deployment. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BedrockCustomModelDeploymentMetadata:
    out: BedrockCustomModelDeploymentMetadata = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    return out
