"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#LambdaFunctionUtilizationMetrics``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer.types.lambda_function_utilization_metric

LambdaFunctionUtilizationMetrics: TypeAlias = list[
    "capo_compute_optimizer.types.lambda_function_utilization_metric.LambdaFunctionUtilizationMetric"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> LambdaFunctionUtilizationMetrics:
    import capo_compute_optimizer.types.lambda_function_utilization_metric

    out: LambdaFunctionUtilizationMetrics = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.lambda_function_utilization_metric._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> LambdaFunctionUtilizationMetrics:
    import capo_compute_optimizer.types.lambda_function_utilization_metric

    out: LambdaFunctionUtilizationMetrics = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.lambda_function_utilization_metric._deserialize_cbor(
                item
            )
        )
    return out
