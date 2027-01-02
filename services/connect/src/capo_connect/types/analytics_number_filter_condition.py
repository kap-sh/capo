"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsNumberFilterCondition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.analytics_filter_key_type
    import capo_connect.types.analytics_number_condition_comparison
    import capo_connect.types.analytics_widget_double_list
    import capo_connect.types.analytics_widget_unit
    import capo_connect.types.string


class AnalyticsNumberFilterCondition(TypedDict, closed=True):
    key: "capo_connect.types.string.String"
    """<p>The filter key. Valid values are a predefined attribute key, followed by a double colon and a value. An example is <code>Language::English</code>.</p>"""
    comparison: "capo_connect.types.analytics_number_condition_comparison.AnalyticsNumberConditionComparison"
    """<p>The comparison operator. Valid values: <code>LESSER</code> | <code>LESSER_OR_EQUAL</code> | <code>GREATER</code> | <code>GREATER_OR_EQUAL</code> | <code>BETWEEN</code> | <code>EQUAL</code>.</p>"""
    values: "capo_connect.types.analytics_widget_double_list.AnalyticsWidgetDoubleList"
    """<p>The values to compare against.</p>"""
    filter_key_type: NotRequired[
        "capo_connect.types.analytics_filter_key_type.AnalyticsFilterKeyType"
    ]
    """<p>The type of the filter key. Valid values: <code>PROFICIENCY</code>.</p>"""
    unit: NotRequired["capo_connect.types.analytics_widget_unit.AnalyticsWidgetUnit"]
    """<p>The unit of the values. Valid values: <code>SECONDS</code> | <code>MINUTES</code> | <code>HOURS</code> | <code>DAYS</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsNumberFilterCondition) -> dict:
    out: dict = {}
    out["Key"] = value["key"]
    import capo_connect.types.analytics_number_condition_comparison

    out["Comparison"] = (
        capo_connect.types.analytics_number_condition_comparison._serialize_json(
            value["comparison"]
        )
    )
    import capo_connect.types.analytics_widget_double_list

    out["Values"] = capo_connect.types.analytics_widget_double_list._serialize_json(
        value["values"]
    )
    if "filter_key_type" in value:
        out["FilterKeyType"] = value["filter_key_type"]
    if "unit" in value:
        import capo_connect.types.analytics_widget_unit

        out["Unit"] = capo_connect.types.analytics_widget_unit._serialize_json(
            value["unit"]
        )
    return out


def _deserialize_json(data: dict) -> AnalyticsNumberFilterCondition:
    out: AnalyticsNumberFilterCondition = {}  # type: ignore[typeddict-item]
    if data.get("Key") is not None:
        out["key"] = data["Key"]
    else:
        out["key"] = ""
    if data.get("Comparison") is not None:
        import capo_connect.types.analytics_number_condition_comparison

        out["comparison"] = (
            capo_connect.types.analytics_number_condition_comparison._deserialize_json(
                data["Comparison"]
            )
        )
    else:
        import typing

        out["comparison"] = typing.cast(
            "capo_connect.types.analytics_number_condition_comparison.AnalyticsNumberConditionComparison",
            "",
        )
    if data.get("Values") is not None:
        import capo_connect.types.analytics_widget_double_list

        out["values"] = (
            capo_connect.types.analytics_widget_double_list._deserialize_json(
                data["Values"]
            )
        )
    else:
        out["values"] = []
    if data.get("FilterKeyType") is not None:
        out["filter_key_type"] = data["FilterKeyType"]
    if data.get("Unit") is not None:
        import capo_connect.types.analytics_widget_unit

        out["unit"] = capo_connect.types.analytics_widget_unit._deserialize_json(
            data["Unit"]
        )
    return out
