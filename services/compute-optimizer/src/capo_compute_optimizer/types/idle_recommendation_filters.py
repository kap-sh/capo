"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#IdleRecommendationFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer.types.idle_recommendation_filter

IdleRecommendationFilters: TypeAlias = list[
    "capo_compute_optimizer.types.idle_recommendation_filter.IdleRecommendationFilter"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: IdleRecommendationFilters) -> list:
    import capo_compute_optimizer.types.idle_recommendation_filter

    out: list = []
    for item in value:
        out.append(
            capo_compute_optimizer.types.idle_recommendation_filter._serialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: IdleRecommendationFilters) -> list:
    import capo_compute_optimizer.types.idle_recommendation_filter

    out: list = []
    for item in value:
        out.append(
            capo_compute_optimizer.types.idle_recommendation_filter._serialize_cbor(
                item
            )
        )
    return out
