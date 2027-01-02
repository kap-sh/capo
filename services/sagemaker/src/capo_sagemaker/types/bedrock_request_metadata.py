"""Generated from Smithy shape ``com.amazonaws.sagemaker#BedrockRequestMetadata``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.bedrock_request_metadata_key
    import capo_sagemaker.types.bedrock_request_metadata_value

BedrockRequestMetadata: TypeAlias = dict[
    "capo_sagemaker.types.bedrock_request_metadata_key.BedrockRequestMetadataKey",
    "capo_sagemaker.types.bedrock_request_metadata_value.BedrockRequestMetadataValue",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(input_to_serialize: BedrockRequestMetadata) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_aws_json_1_1(data: dict) -> BedrockRequestMetadata:
    out: BedrockRequestMetadata = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
