"""Generated from Smithy shape ``com.amazonaws.resiliencehub#BatchUpdateRecommendationStatusSuccessfulEntries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehub.types.batch_update_recommendation_status_successful_entry

BatchUpdateRecommendationStatusSuccessfulEntries: TypeAlias = list[
    "capo_resiliencehub.types.batch_update_recommendation_status_successful_entry.BatchUpdateRecommendationStatusSuccessfulEntry"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchUpdateRecommendationStatusSuccessfulEntries:
    import capo_resiliencehub.types.batch_update_recommendation_status_successful_entry

    out: BatchUpdateRecommendationStatusSuccessfulEntries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_resiliencehub.types.batch_update_recommendation_status_successful_entry._deserialize_json(
                item
            )
        )
    return out
