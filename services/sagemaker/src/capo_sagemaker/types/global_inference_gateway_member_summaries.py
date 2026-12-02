"""Generated from Smithy shape ``com.amazonaws.sagemaker#GlobalInferenceGatewayMemberSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.global_inference_gateway_member_summary

GlobalInferenceGatewayMemberSummaries: TypeAlias = list[
    "capo_sagemaker.types.global_inference_gateway_member_summary.GlobalInferenceGatewayMemberSummary"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: GlobalInferenceGatewayMemberSummaries) -> list:
    import capo_sagemaker.types.global_inference_gateway_member_summary

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker.types.global_inference_gateway_member_summary.serialize_aws_json_1_1(
                item
            )
        )
    return out


def deserialize_aws_json_1_1(data: list) -> GlobalInferenceGatewayMemberSummaries:
    import capo_sagemaker.types.global_inference_gateway_member_summary

    out: GlobalInferenceGatewayMemberSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.global_inference_gateway_member_summary.deserialize_aws_json_1_1(
                item
            )
        )
    return out
