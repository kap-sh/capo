"""Generated from Smithy shape ``com.amazonaws.codegurureviewer#RecommendationSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeguru_reviewer.types.recommendation_summary

RecommendationSummaries: TypeAlias = list[
    "capo_codeguru_reviewer.types.recommendation_summary.RecommendationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RecommendationSummaries:
    import capo_codeguru_reviewer.types.recommendation_summary

    out: RecommendationSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codeguru_reviewer.types.recommendation_summary._deserialize_json(item)
        )
    return out
