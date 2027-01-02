"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#RecommendedOptionProjectedMetrics``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer.types.recommended_option_projected_metric

RecommendedOptionProjectedMetrics: TypeAlias = list[
    "capo_compute_optimizer.types.recommended_option_projected_metric.RecommendedOptionProjectedMetric"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> RecommendedOptionProjectedMetrics:
    import capo_compute_optimizer.types.recommended_option_projected_metric

    out: RecommendedOptionProjectedMetrics = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.recommended_option_projected_metric._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> RecommendedOptionProjectedMetrics:
    import capo_compute_optimizer.types.recommended_option_projected_metric

    out: RecommendedOptionProjectedMetrics = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.recommended_option_projected_metric._deserialize_cbor(
                item
            )
        )
    return out
