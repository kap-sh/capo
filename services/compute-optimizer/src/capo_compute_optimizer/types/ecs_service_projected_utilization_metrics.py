"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#ECSServiceProjectedUtilizationMetrics``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer.types.ecs_service_projected_utilization_metric

ECSServiceProjectedUtilizationMetrics: TypeAlias = list[
    "capo_compute_optimizer.types.ecs_service_projected_utilization_metric.ECSServiceProjectedUtilizationMetric"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ECSServiceProjectedUtilizationMetrics:
    import capo_compute_optimizer.types.ecs_service_projected_utilization_metric

    out: ECSServiceProjectedUtilizationMetrics = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.ecs_service_projected_utilization_metric._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ECSServiceProjectedUtilizationMetrics:
    import capo_compute_optimizer.types.ecs_service_projected_utilization_metric

    out: ECSServiceProjectedUtilizationMetrics = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.ecs_service_projected_utilization_metric._deserialize_cbor(
                item
            )
        )
    return out
