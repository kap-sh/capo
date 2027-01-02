"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#RDSDatabaseRecommendedOptionProjectedMetrics``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer.types.rds_database_recommended_option_projected_metric

RDSDatabaseRecommendedOptionProjectedMetrics: TypeAlias = list[
    "capo_compute_optimizer.types.rds_database_recommended_option_projected_metric.RDSDatabaseRecommendedOptionProjectedMetric"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(
    data: list,
) -> RDSDatabaseRecommendedOptionProjectedMetrics:
    import capo_compute_optimizer.types.rds_database_recommended_option_projected_metric

    out: RDSDatabaseRecommendedOptionProjectedMetrics = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.rds_database_recommended_option_projected_metric._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> RDSDatabaseRecommendedOptionProjectedMetrics:
    import capo_compute_optimizer.types.rds_database_recommended_option_projected_metric

    out: RDSDatabaseRecommendedOptionProjectedMetrics = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.rds_database_recommended_option_projected_metric._deserialize_cbor(
                item
            )
        )
    return out
