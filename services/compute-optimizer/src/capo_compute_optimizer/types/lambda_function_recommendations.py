"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#LambdaFunctionRecommendations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer.types.lambda_function_recommendation

LambdaFunctionRecommendations: TypeAlias = list[
    "capo_compute_optimizer.types.lambda_function_recommendation.LambdaFunctionRecommendation"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> LambdaFunctionRecommendations:
    import capo_compute_optimizer.types.lambda_function_recommendation

    out: LambdaFunctionRecommendations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.lambda_function_recommendation._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> LambdaFunctionRecommendations:
    import capo_compute_optimizer.types.lambda_function_recommendation

    out: LambdaFunctionRecommendations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.lambda_function_recommendation._deserialize_cbor(
                item
            )
        )
    return out
