"""Generated from Smithy shape ``com.amazonaws.quicksight#NamedEntityDefinitionMetric``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.aggregation_function_parameters
    import capo_quicksight.types.named_entity_agg_type


class NamedEntityDefinitionMetric(TypedDict, closed=True):
    aggregation: NotRequired[
        "capo_quicksight.types.named_entity_agg_type.NamedEntityAggType"
    ]
    """<p>The aggregation of a named entity. Valid values for this structure are <code>SUM</code>, <code>MIN</code>, <code>MAX</code>, <code>COUNT</code>, <code>AVERAGE</code>, <code>DISTINCT_COUNT</code>, <code>STDEV</code>, <code>STDEVP</code>, <code>VAR</code>, <code>VARP</code>, <code>PERCENTILE</code>, <code>MEDIAN</code>, and <code>CUSTOM</code>.</p>"""
    aggregation_function_parameters: NotRequired[
        "capo_quicksight.types.aggregation_function_parameters.AggregationFunctionParameters"
    ]
    """<p>The additional parameters for an aggregation function.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: NamedEntityDefinitionMetric) -> dict:
    out: dict = {}
    if "aggregation" in value:
        import capo_quicksight.types.named_entity_agg_type

        out["Aggregation"] = (
            capo_quicksight.types.named_entity_agg_type._serialize_json(
                value["aggregation"]
            )
        )
    if "aggregation_function_parameters" in value:
        import capo_quicksight.types.aggregation_function_parameters

        out["AggregationFunctionParameters"] = (
            capo_quicksight.types.aggregation_function_parameters._serialize_json(
                value["aggregation_function_parameters"]
            )
        )
    return out


def _deserialize_json(data: dict) -> NamedEntityDefinitionMetric:
    out: NamedEntityDefinitionMetric = {}  # type: ignore[typeddict-item]
    if data.get("Aggregation") is not None:
        import capo_quicksight.types.named_entity_agg_type

        out["aggregation"] = (
            capo_quicksight.types.named_entity_agg_type._deserialize_json(
                data["Aggregation"]
            )
        )
    if data.get("AggregationFunctionParameters") is not None:
        import capo_quicksight.types.aggregation_function_parameters

        out["aggregation_function_parameters"] = (
            capo_quicksight.types.aggregation_function_parameters._deserialize_json(
                data["AggregationFunctionParameters"]
            )
        )
    return out
