"""Generated from Smithy shape ``com.amazonaws.ioteventsdata#SimpleRuleEvaluation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_events_data.types.comparison_operator
    import capo_iot_events_data.types.input_property_value
    import capo_iot_events_data.types.threshold_value


class SimpleRuleEvaluation(TypedDict, closed=True):
    input_property_value: NotRequired[
        "capo_iot_events_data.types.input_property_value.InputPropertyValue"
    ]
    """<p>The value of the input property, on the left side of the comparison operator.</p>"""
    operator: NotRequired[
        "capo_iot_events_data.types.comparison_operator.ComparisonOperator"
    ]
    """<p>The comparison operator.</p>"""
    threshold_value: NotRequired[
        "capo_iot_events_data.types.threshold_value.ThresholdValue"
    ]
    """<p>The threshold value, on the right side of the comparison operator.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SimpleRuleEvaluation:
    out: SimpleRuleEvaluation = {}  # type: ignore[typeddict-item]
    if data.get("inputPropertyValue") is not None:
        out["input_property_value"] = data["inputPropertyValue"]
    if data.get("operator") is not None:
        import capo_iot_events_data.types.comparison_operator

        out["operator"] = (
            capo_iot_events_data.types.comparison_operator._deserialize_json(
                data["operator"]
            )
        )
    if data.get("thresholdValue") is not None:
        out["threshold_value"] = data["thresholdValue"]
    return out
