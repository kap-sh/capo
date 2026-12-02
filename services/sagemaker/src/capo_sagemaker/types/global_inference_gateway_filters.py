"""Generated from Smithy shape ``com.amazonaws.sagemaker#GlobalInferenceGatewayFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.global_inference_gateway_filter

GlobalInferenceGatewayFilters: TypeAlias = list[
    "capo_sagemaker.types.global_inference_gateway_filter.GlobalInferenceGatewayFilter"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: GlobalInferenceGatewayFilters) -> list:
    import capo_sagemaker.types.global_inference_gateway_filter

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker.types.global_inference_gateway_filter.serialize_aws_json_1_1(
                item
            )
        )
    return out


def deserialize_aws_json_1_1(data: list) -> GlobalInferenceGatewayFilters:
    import capo_sagemaker.types.global_inference_gateway_filter

    out: GlobalInferenceGatewayFilters = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.global_inference_gateway_filter.deserialize_aws_json_1_1(
                item
            )
        )
    return out
