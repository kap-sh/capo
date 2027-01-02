"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#RecommendationSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer.types.recommendation_summary

RecommendationSummaries: TypeAlias = list[
    "capo_compute_optimizer.types.recommendation_summary.RecommendationSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> RecommendationSummaries:
    import capo_compute_optimizer.types.recommendation_summary

    out: RecommendationSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.recommendation_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> RecommendationSummaries:
    import capo_compute_optimizer.types.recommendation_summary

    out: RecommendationSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.recommendation_summary._deserialize_cbor(item)
        )
    return out
