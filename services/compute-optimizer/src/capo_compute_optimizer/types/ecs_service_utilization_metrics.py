"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#ECSServiceUtilizationMetrics``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer.types.ecs_service_utilization_metric

ECSServiceUtilizationMetrics: TypeAlias = list[
    "capo_compute_optimizer.types.ecs_service_utilization_metric.ECSServiceUtilizationMetric"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ECSServiceUtilizationMetrics:
    import capo_compute_optimizer.types.ecs_service_utilization_metric

    out: ECSServiceUtilizationMetrics = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.ecs_service_utilization_metric._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ECSServiceUtilizationMetrics:
    import capo_compute_optimizer.types.ecs_service_utilization_metric

    out: ECSServiceUtilizationMetrics = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.ecs_service_utilization_metric._deserialize_cbor(
                item
            )
        )
    return out
