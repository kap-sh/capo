"""Generated from Smithy shape ``com.amazonaws.sagemaker#GlobalInferenceGatewayMemberSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.global_inference_gateway_member_summary

GlobalInferenceGatewayMemberSummaries: TypeAlias = list[
    "capo_sagemaker.types.global_inference_gateway_member_summary.GlobalInferenceGatewayMemberSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> GlobalInferenceGatewayMemberSummaries:
    import capo_sagemaker.types.global_inference_gateway_member_summary

    out: GlobalInferenceGatewayMemberSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.global_inference_gateway_member_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
