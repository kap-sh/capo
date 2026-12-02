"""Generated from Smithy shape ``com.amazonaws.sagemaker#GlobalInferenceGatewaySummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.global_inference_gateway_summary

GlobalInferenceGatewaySummaries: TypeAlias = list[
    "capo_sagemaker.types.global_inference_gateway_summary.GlobalInferenceGatewaySummary"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: GlobalInferenceGatewaySummaries) -> list:
    import capo_sagemaker.types.global_inference_gateway_summary

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker.types.global_inference_gateway_summary.serialize_aws_json_1_1(
                item
            )
        )
    return out


def deserialize_aws_json_1_1(data: list) -> GlobalInferenceGatewaySummaries:
    import capo_sagemaker.types.global_inference_gateway_summary

    out: GlobalInferenceGatewaySummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.global_inference_gateway_summary.deserialize_aws_json_1_1(
                item
            )
        )
    return out
