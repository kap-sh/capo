"""Generated from Smithy shape ``com.amazonaws.quicksight#TopicIRComparisonMethod``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.comparison_method_type
    import capo_quicksight.types.integer
    import capo_quicksight.types.topic_time_granularity


class TopicIRComparisonMethod(TypedDict, closed=True):
    type: NotRequired[
        "capo_quicksight.types.comparison_method_type.ComparisonMethodType"
    ]
    """<p>The type for the <code>TopicIRComparisonMethod</code>.</p>"""
    period: NotRequired[
        "capo_quicksight.types.topic_time_granularity.TopicTimeGranularity"
    ]
    """<p>The period for the <code>TopicIRComparisonMethod</code>.</p>"""
    window_size: "capo_quicksight.types.integer.Integer"
    """<p>The window size for the <code>TopicIRComparisonMethod</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TopicIRComparisonMethod) -> dict:
    out: dict = {}
    if "type" in value:
        import capo_quicksight.types.comparison_method_type

        out["Type"] = capo_quicksight.types.comparison_method_type._serialize_json(
            value["type"]
        )
    if "period" in value:
        import capo_quicksight.types.topic_time_granularity

        out["Period"] = capo_quicksight.types.topic_time_granularity._serialize_json(
            value["period"]
        )
    out["WindowSize"] = value.get("window_size", 0)
    return out


def _deserialize_json(data: dict) -> TopicIRComparisonMethod:
    out: TopicIRComparisonMethod = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_quicksight.types.comparison_method_type

        out["type"] = capo_quicksight.types.comparison_method_type._deserialize_json(
            data["Type"]
        )
    if data.get("Period") is not None:
        import capo_quicksight.types.topic_time_granularity

        out["period"] = capo_quicksight.types.topic_time_granularity._deserialize_json(
            data["Period"]
        )
    if data.get("WindowSize") is not None:
        out["window_size"] = data["WindowSize"]
    else:
        out["window_size"] = 0
    return out
