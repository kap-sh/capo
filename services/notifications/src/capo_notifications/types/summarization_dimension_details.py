"""Generated from Smithy shape ``com.amazonaws.notifications#SummarizationDimensionDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_notifications.types.summarization_dimension_detail

SummarizationDimensionDetails: TypeAlias = list[
    "capo_notifications.types.summarization_dimension_detail.SummarizationDimensionDetail"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SummarizationDimensionDetails:
    import capo_notifications.types.summarization_dimension_detail

    out: SummarizationDimensionDetails = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_notifications.types.summarization_dimension_detail._deserialize_json(
                item
            )
        )
    return out
