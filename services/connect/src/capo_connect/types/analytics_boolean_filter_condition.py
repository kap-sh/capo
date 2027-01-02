"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsBooleanFilterCondition``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.analytics_boolean_condition_comparison
    import capo_connect.types.string


class AnalyticsBooleanFilterCondition(TypedDict, closed=True):
    key: "capo_connect.types.string.String"
    """<p>The filter key. Valid values: <code>Q_CONNECT_ENABLED</code>.</p>"""
    comparison: "capo_connect.types.analytics_boolean_condition_comparison.AnalyticsBooleanConditionComparison"
    """<p>The comparison operator. Valid values: <code>IS_TRUE</code> | <code>IS_FALSE</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsBooleanFilterCondition) -> dict:
    out: dict = {}
    out["Key"] = value["key"]
    import capo_connect.types.analytics_boolean_condition_comparison

    out["Comparison"] = (
        capo_connect.types.analytics_boolean_condition_comparison._serialize_json(
            value["comparison"]
        )
    )
    return out


def _deserialize_json(data: dict) -> AnalyticsBooleanFilterCondition:
    out: AnalyticsBooleanFilterCondition = {}  # type: ignore[typeddict-item]
    if data.get("Key") is not None:
        out["key"] = data["Key"]
    else:
        out["key"] = ""
    if data.get("Comparison") is not None:
        import capo_connect.types.analytics_boolean_condition_comparison

        out["comparison"] = (
            capo_connect.types.analytics_boolean_condition_comparison._deserialize_json(
                data["Comparison"]
            )
        )
    else:
        import typing

        out["comparison"] = typing.cast(
            "capo_connect.types.analytics_boolean_condition_comparison.AnalyticsBooleanConditionComparison",
            "",
        )
    return out
