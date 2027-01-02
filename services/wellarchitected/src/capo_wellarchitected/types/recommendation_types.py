"""Generated from Smithy shape ``com.amazonaws.wellarchitected#RecommendationTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.recommendation_type

RecommendationTypes: TypeAlias = list[
    "capo_wellarchitected.types.recommendation_type.RecommendationType"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RecommendationTypes) -> list:
    import capo_wellarchitected.types.recommendation_type

    out: list = []
    for item in value:
        out.append(capo_wellarchitected.types.recommendation_type._serialize_json(item))
    return out
