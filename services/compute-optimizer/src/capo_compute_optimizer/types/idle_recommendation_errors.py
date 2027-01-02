"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#IdleRecommendationErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer.types.idle_recommendation_error

IdleRecommendationErrors: TypeAlias = list[
    "capo_compute_optimizer.types.idle_recommendation_error.IdleRecommendationError"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> IdleRecommendationErrors:
    import capo_compute_optimizer.types.idle_recommendation_error

    out: IdleRecommendationErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.idle_recommendation_error._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> IdleRecommendationErrors:
    import capo_compute_optimizer.types.idle_recommendation_error

    out: IdleRecommendationErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.idle_recommendation_error._deserialize_cbor(
                item
            )
        )
    return out
