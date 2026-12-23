"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsStringFilterCondition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.analytics_filter_key_type
    import capo_connect.types.analytics_string_condition_comparison
    import capo_connect.types.analytics_widget_string_list
    import capo_connect.types.string


class AnalyticsStringFilterCondition(TypedDict, closed=True):
    key: "capo_connect.types.string.String"
    """<p>The filter key.</p>"""
    comparison: "capo_connect.types.analytics_string_condition_comparison.AnalyticsStringConditionComparison"
    """<p>The comparison operator. Valid values: <code>MATCHES_ANY</code> | <code>NOT_EXISTS</code>.</p>"""
    values: NotRequired[
        "capo_connect.types.analytics_widget_string_list.AnalyticsWidgetStringList"
    ]
    """<p>The values to compare against.</p>"""
    filter_key_type: NotRequired[
        "capo_connect.types.analytics_filter_key_type.AnalyticsFilterKeyType"
    ]
    """<p>The type of the filter key.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: AnalyticsStringFilterCondition) -> dict:
    out: dict = {}
    out["Key"] = value["key"]
    import capo_connect.types.analytics_string_condition_comparison

    out["Comparison"] = (
        capo_connect.types.analytics_string_condition_comparison.serialize_json(
            value["comparison"]
        )
    )
    if "values" in value:
        import capo_connect.types.analytics_widget_string_list

        out["Values"] = capo_connect.types.analytics_widget_string_list.serialize_json(
            value["values"]
        )
    if "filter_key_type" in value:
        out["FilterKeyType"] = value["filter_key_type"]
    return out


def deserialize_json(data: dict) -> AnalyticsStringFilterCondition:
    out: AnalyticsStringFilterCondition = {}  # type: ignore[typeddict-item]
    if data.get("Key") is not None:
        out["key"] = data["Key"]
    else:
        out["key"] = ""
    if data.get("Comparison") is not None:
        import capo_connect.types.analytics_string_condition_comparison

        out["comparison"] = (
            capo_connect.types.analytics_string_condition_comparison.deserialize_json(
                data["Comparison"]
            )
        )
    else:
        import typing

        out["comparison"] = typing.cast(
            "capo_connect.types.analytics_string_condition_comparison.AnalyticsStringConditionComparison",
            "",
        )
    if data.get("Values") is not None:
        import capo_connect.types.analytics_widget_string_list

        out["values"] = (
            capo_connect.types.analytics_widget_string_list.deserialize_json(
                data["Values"]
            )
        )
    if data.get("FilterKeyType") is not None:
        out["filter_key_type"] = data["FilterKeyType"]
    return out
