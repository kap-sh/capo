"""Generated from Smithy shape ``com.amazonaws.sagemaker#BedrockModelSource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.bedrock_request_metadata
    import capo_sagemaker.types.string


class BedrockModelSource(TypedDict, closed=True):
    model_id: NotRequired["capo_sagemaker.types.string.String"]
    """<p>The ID of the Amazon Bedrock model.</p>"""
    request_metadata: NotRequired[
        "capo_sagemaker.types.bedrock_request_metadata.BedrockRequestMetadata"
    ]
    """<p>Limits monitoring to the model invocations that carry these Amazon Bedrock request metadata entries. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/cost-mgmt-request-metadata.html">request metadata</a> in the <i>Amazon Bedrock User Guide</i>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BedrockModelSource) -> dict:
    out: dict = {}
    if "model_id" in value:
        out["ModelId"] = value["model_id"]
    if "request_metadata" in value:
        import capo_sagemaker.types.bedrock_request_metadata

        out["RequestMetadata"] = (
            capo_sagemaker.types.bedrock_request_metadata._serialize_aws_json_1_1(
                value["request_metadata"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> BedrockModelSource:
    out: BedrockModelSource = {}  # type: ignore[typeddict-item]
    if data.get("ModelId") is not None:
        out["model_id"] = data["ModelId"]
    if data.get("RequestMetadata") is not None:
        import capo_sagemaker.types.bedrock_request_metadata

        out["request_metadata"] = (
            capo_sagemaker.types.bedrock_request_metadata._deserialize_aws_json_1_1(
                data["RequestMetadata"]
            )
        )
    return out
