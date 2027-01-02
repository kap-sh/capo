"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#TestingRecommendationsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.testing_recommendation

TestingRecommendationsList: TypeAlias = list[
    "capo_resiliencehubv2.types.testing_recommendation.TestingRecommendation"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TestingRecommendationsList:
    import capo_resiliencehubv2.types.testing_recommendation

    out: TestingRecommendationsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_resiliencehubv2.types.testing_recommendation._deserialize_json(item)
        )
    return out
