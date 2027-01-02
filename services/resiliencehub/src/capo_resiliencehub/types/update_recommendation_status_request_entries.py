"""Generated from Smithy shape ``com.amazonaws.resiliencehub#UpdateRecommendationStatusRequestEntries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehub.types.update_recommendation_status_request_entry

UpdateRecommendationStatusRequestEntries: TypeAlias = list[
    "capo_resiliencehub.types.update_recommendation_status_request_entry.UpdateRecommendationStatusRequestEntry"
]


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateRecommendationStatusRequestEntries) -> list:
    import capo_resiliencehub.types.update_recommendation_status_request_entry

    out: list = []
    for item in value:
        out.append(
            capo_resiliencehub.types.update_recommendation_status_request_entry._serialize_json(
                item
            )
        )
    return out
