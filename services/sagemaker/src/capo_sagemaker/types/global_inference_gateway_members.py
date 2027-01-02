"""Generated from Smithy shape ``com.amazonaws.sagemaker#GlobalInferenceGatewayMembers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.global_inference_gateway_member

GlobalInferenceGatewayMembers: TypeAlias = list[
    "capo_sagemaker.types.global_inference_gateway_member.GlobalInferenceGatewayMember"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GlobalInferenceGatewayMembers) -> list:
    import capo_sagemaker.types.global_inference_gateway_member

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker.types.global_inference_gateway_member._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> GlobalInferenceGatewayMembers:
    import capo_sagemaker.types.global_inference_gateway_member

    out: GlobalInferenceGatewayMembers = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.global_inference_gateway_member._deserialize_aws_json_1_1(
                item
            )
        )
    return out
