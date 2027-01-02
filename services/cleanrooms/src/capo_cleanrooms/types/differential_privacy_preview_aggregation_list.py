"""Generated from Smithy shape ``com.amazonaws.cleanrooms#DifferentialPrivacyPreviewAggregationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.differential_privacy_preview_aggregation

DifferentialPrivacyPreviewAggregationList: TypeAlias = list[
    "capo_cleanrooms.types.differential_privacy_preview_aggregation.DifferentialPrivacyPreviewAggregation"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DifferentialPrivacyPreviewAggregationList:
    import capo_cleanrooms.types.differential_privacy_preview_aggregation

    out: DifferentialPrivacyPreviewAggregationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cleanrooms.types.differential_privacy_preview_aggregation._deserialize_json(
                item
            )
        )
    return out
