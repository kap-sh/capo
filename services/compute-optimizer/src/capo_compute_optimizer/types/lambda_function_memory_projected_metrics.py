"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#LambdaFunctionMemoryProjectedMetrics``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer.types.lambda_function_memory_projected_metric

LambdaFunctionMemoryProjectedMetrics: TypeAlias = list[
    "capo_compute_optimizer.types.lambda_function_memory_projected_metric.LambdaFunctionMemoryProjectedMetric"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> LambdaFunctionMemoryProjectedMetrics:
    import capo_compute_optimizer.types.lambda_function_memory_projected_metric

    out: LambdaFunctionMemoryProjectedMetrics = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.lambda_function_memory_projected_metric._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> LambdaFunctionMemoryProjectedMetrics:
    import capo_compute_optimizer.types.lambda_function_memory_projected_metric

    out: LambdaFunctionMemoryProjectedMetrics = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.lambda_function_memory_projected_metric._deserialize_cbor(
                item
            )
        )
    return out
