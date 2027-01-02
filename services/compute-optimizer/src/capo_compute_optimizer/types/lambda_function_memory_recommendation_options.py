"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#LambdaFunctionMemoryRecommendationOptions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer.types.lambda_function_memory_recommendation_option

LambdaFunctionMemoryRecommendationOptions: TypeAlias = list[
    "capo_compute_optimizer.types.lambda_function_memory_recommendation_option.LambdaFunctionMemoryRecommendationOption"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> LambdaFunctionMemoryRecommendationOptions:
    import capo_compute_optimizer.types.lambda_function_memory_recommendation_option

    out: LambdaFunctionMemoryRecommendationOptions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.lambda_function_memory_recommendation_option._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> LambdaFunctionMemoryRecommendationOptions:
    import capo_compute_optimizer.types.lambda_function_memory_recommendation_option

    out: LambdaFunctionMemoryRecommendationOptions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.lambda_function_memory_recommendation_option._deserialize_cbor(
                item
            )
        )
    return out
