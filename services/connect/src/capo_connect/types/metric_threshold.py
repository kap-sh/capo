"""Generated from Smithy shape ``com.amazonaws.connect#MetricThreshold``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.analytics_widget_unit
    import capo_connect.types.metric_threshold_comparison
    import capo_connect.types.threshold_value


class MetricThreshold(TypedDict, closed=True):
    comparison: (
        "capo_connect.types.metric_threshold_comparison.MetricThresholdComparison"
    )
    """<p>The comparison operator. Valid values: <code>LESSER</code> | <code>LESSER_OR_EQUAL</code> | <code>GREATER</code>.</p>"""
    threshold_value: "capo_connect.types.threshold_value.ThresholdValue"
    """<p>The threshold value.</p>"""
    unit: NotRequired["capo_connect.types.analytics_widget_unit.AnalyticsWidgetUnit"]
    """<p>The unit of the threshold value. Valid values: <code>SECONDS</code> | <code>MINUTES</code> | <code>HOURS</code> | <code>DAYS</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MetricThreshold) -> dict:
    out: dict = {}
    import capo_connect.types.metric_threshold_comparison

    out["Comparison"] = capo_connect.types.metric_threshold_comparison._serialize_json(
        value["comparison"]
    )
    out["ThresholdValue"] = (
        "NaN"
        if value["threshold_value"] != value["threshold_value"]
        else "Infinity"
        if value["threshold_value"] == float("inf")
        else "-Infinity"
        if value["threshold_value"] == float("-inf")
        else value["threshold_value"]
    )
    if "unit" in value:
        import capo_connect.types.analytics_widget_unit

        out["Unit"] = capo_connect.types.analytics_widget_unit._serialize_json(
            value["unit"]
        )
    return out


def _deserialize_json(data: dict) -> MetricThreshold:
    out: MetricThreshold = {}  # type: ignore[typeddict-item]
    if data.get("Comparison") is not None:
        import capo_connect.types.metric_threshold_comparison

        out["comparison"] = (
            capo_connect.types.metric_threshold_comparison._deserialize_json(
                data["Comparison"]
            )
        )
    else:
        import typing

        out["comparison"] = typing.cast(
            "capo_connect.types.metric_threshold_comparison.MetricThresholdComparison",
            "",
        )
    if data.get("ThresholdValue") is not None:
        out["threshold_value"] = float(data["ThresholdValue"])
    else:
        out["threshold_value"] = 0.0
    if data.get("Unit") is not None:
        import capo_connect.types.analytics_widget_unit

        out["unit"] = capo_connect.types.analytics_widget_unit._deserialize_json(
            data["Unit"]
        )
    return out
