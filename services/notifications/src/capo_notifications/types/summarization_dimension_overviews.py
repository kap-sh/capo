"""Generated from Smithy shape ``com.amazonaws.notifications#SummarizationDimensionOverviews``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_notifications.types.summarization_dimension_overview

SummarizationDimensionOverviews: TypeAlias = list[
    "capo_notifications.types.summarization_dimension_overview.SummarizationDimensionOverview"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SummarizationDimensionOverviews:
    import capo_notifications.types.summarization_dimension_overview

    out: SummarizationDimensionOverviews = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_notifications.types.summarization_dimension_overview._deserialize_json(
                item
            )
        )
    return out
