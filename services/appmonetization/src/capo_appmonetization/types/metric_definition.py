"""Generated from Smithy shape ``com.amazonaws.appmonetization#MetricDefinition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.aggregation_function
    import capo_appmonetization.types.group_by_field_list
    import capo_appmonetization.types.identifier_field
    import capo_appmonetization.types.metric_filter_list
    import capo_appmonetization.types.period_type


class MetricDefinition(TypedDict, closed=True):
    filters: "capo_appmonetization.types.metric_filter_list.MetricFilterList"
    """The predicates selecting which events contribute to the metric. Combined with logical AND."""
    function: "capo_appmonetization.types.aggregation_function.AggregationFunction"
    """The aggregation function applied to matching events (SUM, COUNT, or MAX)."""
    function_field: NotRequired[
        "capo_appmonetization.types.identifier_field.IdentifierField"
    ]
    """The event property key the aggregation function operates on. Required for SUM and MAX; ignored for COUNT."""
    group_by: "capo_appmonetization.types.group_by_field_list.GroupByFieldList"
    """The event fields to group aggregated results by."""
    period: "capo_appmonetization.types.period_type.PeriodType"
    """The reset or rollup period for the aggregation."""


# --- restJson1 ser/de ---
def _serialize_json(value: MetricDefinition) -> dict:
    out: dict = {}
    import capo_appmonetization.types.metric_filter_list

    out["filters"] = capo_appmonetization.types.metric_filter_list._serialize_json(
        value["filters"]
    )
    import capo_appmonetization.types.aggregation_function

    out["function"] = capo_appmonetization.types.aggregation_function._serialize_json(
        value["function"]
    )
    if "function_field" in value:
        out["functionField"] = value["function_field"]
    import capo_appmonetization.types.group_by_field_list

    out["groupBy"] = capo_appmonetization.types.group_by_field_list._serialize_json(
        value["group_by"]
    )
    import capo_appmonetization.types.period_type

    out["period"] = capo_appmonetization.types.period_type._serialize_json(
        value["period"]
    )
    return out


def _deserialize_json(data: dict) -> MetricDefinition:
    out: MetricDefinition = {}  # type: ignore[typeddict-item]
    if data.get("filters") is not None:
        import capo_appmonetization.types.metric_filter_list

        out["filters"] = (
            capo_appmonetization.types.metric_filter_list._deserialize_json(
                data["filters"]
            )
        )
    else:
        out["filters"] = []
    if data.get("function") is not None:
        import capo_appmonetization.types.aggregation_function

        out["function"] = (
            capo_appmonetization.types.aggregation_function._deserialize_json(
                data["function"]
            )
        )
    else:
        import typing

        out["function"] = typing.cast(
            "capo_appmonetization.types.aggregation_function.AggregationFunction", ""
        )
    if data.get("functionField") is not None:
        out["function_field"] = data["functionField"]
    if data.get("groupBy") is not None:
        import capo_appmonetization.types.group_by_field_list

        out["group_by"] = (
            capo_appmonetization.types.group_by_field_list._deserialize_json(
                data["groupBy"]
            )
        )
    else:
        out["group_by"] = []
    if data.get("period") is not None:
        import capo_appmonetization.types.period_type

        out["period"] = capo_appmonetization.types.period_type._deserialize_json(
            data["period"]
        )
    else:
        import typing

        out["period"] = typing.cast(
            "capo_appmonetization.types.period_type.PeriodType", ""
        )
    return out
