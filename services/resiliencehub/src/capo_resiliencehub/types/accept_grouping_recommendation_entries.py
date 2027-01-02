"""Generated from Smithy shape ``com.amazonaws.resiliencehub#AcceptGroupingRecommendationEntries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehub.types.accept_grouping_recommendation_entry

AcceptGroupingRecommendationEntries: TypeAlias = list[
    "capo_resiliencehub.types.accept_grouping_recommendation_entry.AcceptGroupingRecommendationEntry"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AcceptGroupingRecommendationEntries) -> list:
    import capo_resiliencehub.types.accept_grouping_recommendation_entry

    out: list = []
    for item in value:
        out.append(
            capo_resiliencehub.types.accept_grouping_recommendation_entry._serialize_json(
                item
            )
        )
    return out
