"""Generated from Smithy shape ``com.amazonaws.devopsagent#RecommendationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_agent.types.recommendation

RecommendationList: TypeAlias = list[
    "capo_devops_agent.types.recommendation.Recommendation"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RecommendationList:
    import capo_devops_agent.types.recommendation

    out: RecommendationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_devops_agent.types.recommendation._deserialize_json(item))
    return out
