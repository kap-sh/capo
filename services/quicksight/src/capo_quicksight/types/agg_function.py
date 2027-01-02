"""Generated from Smithy shape ``com.amazonaws.quicksight#AggFunction``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.agg_function_param_map
    import capo_quicksight.types.agg_type
    import capo_quicksight.types.limited_string
    import capo_quicksight.types.topic_time_granularity


class AggFunction(TypedDict, closed=True):
    aggregation: NotRequired["capo_quicksight.types.agg_type.AggType"]
    """<p>The aggregation of an Agg function.</p>"""
    aggregation_function_parameters: NotRequired[
        "capo_quicksight.types.agg_function_param_map.AggFunctionParamMap"
    ]
    """<p>The aggregation parameters for an Agg function.</p>"""
    period: NotRequired[
        "capo_quicksight.types.topic_time_granularity.TopicTimeGranularity"
    ]
    """<p>The period of an Agg function.</p>"""
    period_field: NotRequired["capo_quicksight.types.limited_string.LimitedString"]
    """<p>The period field for an Agg function.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AggFunction) -> dict:
    out: dict = {}
    if "aggregation" in value:
        import capo_quicksight.types.agg_type

        out["Aggregation"] = capo_quicksight.types.agg_type._serialize_json(
            value["aggregation"]
        )
    if "aggregation_function_parameters" in value:
        import capo_quicksight.types.agg_function_param_map

        out["AggregationFunctionParameters"] = (
            capo_quicksight.types.agg_function_param_map._serialize_json(
                value["aggregation_function_parameters"]
            )
        )
    if "period" in value:
        import capo_quicksight.types.topic_time_granularity

        out["Period"] = capo_quicksight.types.topic_time_granularity._serialize_json(
            value["period"]
        )
    if "period_field" in value:
        out["PeriodField"] = value["period_field"]
    return out


def _deserialize_json(data: dict) -> AggFunction:
    out: AggFunction = {}  # type: ignore[typeddict-item]
    if data.get("Aggregation") is not None:
        import capo_quicksight.types.agg_type

        out["aggregation"] = capo_quicksight.types.agg_type._deserialize_json(
            data["Aggregation"]
        )
    if data.get("AggregationFunctionParameters") is not None:
        import capo_quicksight.types.agg_function_param_map

        out["aggregation_function_parameters"] = (
            capo_quicksight.types.agg_function_param_map._deserialize_json(
                data["AggregationFunctionParameters"]
            )
        )
    if data.get("Period") is not None:
        import capo_quicksight.types.topic_time_granularity

        out["period"] = capo_quicksight.types.topic_time_granularity._deserialize_json(
            data["Period"]
        )
    if data.get("PeriodField") is not None:
        out["period_field"] = data["PeriodField"]
    return out
