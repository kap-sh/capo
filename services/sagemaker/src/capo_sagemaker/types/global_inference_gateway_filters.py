"""Generated from Smithy shape ``com.amazonaws.sagemaker#GlobalInferenceGatewayFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.global_inference_gateway_filter

GlobalInferenceGatewayFilters: TypeAlias = list[
    "capo_sagemaker.types.global_inference_gateway_filter.GlobalInferenceGatewayFilter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GlobalInferenceGatewayFilters) -> list:
    import capo_sagemaker.types.global_inference_gateway_filter

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker.types.global_inference_gateway_filter._serialize_aws_json_1_1(
                item
            )
        )
    return out
