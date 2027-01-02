"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsMetricFilterCondition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.analytics_metric_condition_comparison
    import capo_connect.types.analytics_widget_double_list
    import capo_connect.types.metric_alias


class AnalyticsMetricFilterCondition(TypedDict, closed=True):
    metric_alias: "capo_connect.types.metric_alias.MetricAlias"
    """<p>The alias of the metric.</p> <p> Valid metrics for filtering include: <code>CURRENT_ACTIVE_SLOTS</code> | <code>CURRENT_AGENT_ADHERENCE_STATUS_DURATION</code> | <code>CURRENT_AGENT_SCHEDULE_ADHERENCE</code> | <code>CURRENT_SLOTS_ACTIVE</code>. </p>"""
    comparison: "capo_connect.types.analytics_metric_condition_comparison.AnalyticsMetricConditionComparison"
    """<p>The comparison operator. Valid values: <code>LESSER</code> | <code>LESSER_OR_EQUAL</code> | <code>GREATER</code> | <code>GREATER_OR_EQUAL</code> | <code>EQUAL</code> | <code>NOT_APPLICABLE</code>.</p>"""
    values: NotRequired[
        "capo_connect.types.analytics_widget_double_list.AnalyticsWidgetDoubleList"
    ]
    """<p>The values to compare against.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsMetricFilterCondition) -> dict:
    out: dict = {}
    out["MetricAlias"] = value["metric_alias"]
    import capo_connect.types.analytics_metric_condition_comparison

    out["Comparison"] = (
        capo_connect.types.analytics_metric_condition_comparison._serialize_json(
            value["comparison"]
        )
    )
    if "values" in value:
        import capo_connect.types.analytics_widget_double_list

        out["Values"] = capo_connect.types.analytics_widget_double_list._serialize_json(
            value["values"]
        )
    return out


def _deserialize_json(data: dict) -> AnalyticsMetricFilterCondition:
    out: AnalyticsMetricFilterCondition = {}  # type: ignore[typeddict-item]
    if data.get("MetricAlias") is not None:
        out["metric_alias"] = data["MetricAlias"]
    else:
        out["metric_alias"] = ""
    if data.get("Comparison") is not None:
        import capo_connect.types.analytics_metric_condition_comparison

        out["comparison"] = (
            capo_connect.types.analytics_metric_condition_comparison._deserialize_json(
                data["Comparison"]
            )
        )
    else:
        import typing

        out["comparison"] = typing.cast(
            "capo_connect.types.analytics_metric_condition_comparison.AnalyticsMetricConditionComparison",
            "",
        )
    if data.get("Values") is not None:
        import capo_connect.types.analytics_widget_double_list

        out["values"] = (
            capo_connect.types.analytics_widget_double_list._deserialize_json(
                data["Values"]
            )
        )
    return out
