"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#RecommendationPreferencesDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer.types.recommendation_preferences_detail

RecommendationPreferencesDetails: TypeAlias = list[
    "capo_compute_optimizer.types.recommendation_preferences_detail.RecommendationPreferencesDetail"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> RecommendationPreferencesDetails:
    import capo_compute_optimizer.types.recommendation_preferences_detail

    out: RecommendationPreferencesDetails = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.recommendation_preferences_detail._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> RecommendationPreferencesDetails:
    import capo_compute_optimizer.types.recommendation_preferences_detail

    out: RecommendationPreferencesDetails = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.recommendation_preferences_detail._deserialize_cbor(
                item
            )
        )
    return out
