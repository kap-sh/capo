"""Generated from Smithy shape ``com.amazonaws.resiliencehub#BatchUpdateRecommendationStatusFailedEntries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehub.types.batch_update_recommendation_status_failed_entry

BatchUpdateRecommendationStatusFailedEntries: TypeAlias = list[
    "capo_resiliencehub.types.batch_update_recommendation_status_failed_entry.BatchUpdateRecommendationStatusFailedEntry"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> BatchUpdateRecommendationStatusFailedEntries:
    import capo_resiliencehub.types.batch_update_recommendation_status_failed_entry

    out: BatchUpdateRecommendationStatusFailedEntries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_resiliencehub.types.batch_update_recommendation_status_failed_entry.deserialize_json(
                item
            )
        )
    return out
