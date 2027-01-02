"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#RDSDatabaseProjectedMetrics``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer.types.rds_database_projected_metric

RDSDatabaseProjectedMetrics: TypeAlias = list[
    "capo_compute_optimizer.types.rds_database_projected_metric.RDSDatabaseProjectedMetric"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> RDSDatabaseProjectedMetrics:
    import capo_compute_optimizer.types.rds_database_projected_metric

    out: RDSDatabaseProjectedMetrics = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.rds_database_projected_metric._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> RDSDatabaseProjectedMetrics:
    import capo_compute_optimizer.types.rds_database_projected_metric

    out: RDSDatabaseProjectedMetrics = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.rds_database_projected_metric._deserialize_cbor(
                item
            )
        )
    return out
