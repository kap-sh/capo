"""Generated from Smithy shape ``com.amazonaws.notifications#AggregationDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_notifications.types.summarization_dimension_details


class AggregationDetail(TypedDict, closed=True):
    summarization_dimensions: NotRequired[
        "capo_notifications.types.summarization_dimension_details.SummarizationDimensionDetails"
    ]
    """<p>Properties used to summarize aggregated events.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AggregationDetail:
    out: AggregationDetail = {}  # type: ignore[typeddict-item]
    if data.get("summarizationDimensions") is not None:
        import capo_notifications.types.summarization_dimension_details

        out["summarization_dimensions"] = (
            capo_notifications.types.summarization_dimension_details._deserialize_json(
                data["summarizationDimensions"]
            )
        )
    return out
