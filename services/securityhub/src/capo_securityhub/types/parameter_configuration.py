"""Generated from Smithy shape ``com.amazonaws.securityhub#ParameterConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.parameter_value
    import capo_securityhub.types.parameter_value_type


class ParameterConfiguration(TypedDict, closed=True):
    value_type: NotRequired[
        "capo_securityhub.types.parameter_value_type.ParameterValueType"
    ]
    """<p> Identifies whether a control parameter uses a custom user-defined value or subscribes to the default Security Hub CSPM behavior.</p> <p>When <code>ValueType</code> is set equal to <code>DEFAULT</code>, the default behavior can be a specific Security Hub CSPM default value, or the default behavior can be to ignore a specific parameter. When <code>ValueType</code> is set equal to <code>DEFAULT</code>, Security Hub CSPM ignores user-provided input for the <code>Value</code> field.</p> <p>When <code>ValueType</code> is set equal to <code>CUSTOM</code>, the <code>Value</code> field can't be empty.</p>"""
    value: NotRequired["capo_securityhub.types.parameter_value.ParameterValue"]
    """<p> The current value of a control parameter. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ParameterConfiguration) -> dict:
    out: dict = {}
    if "value_type" in value:
        import capo_securityhub.types.parameter_value_type

        out["ValueType"] = capo_securityhub.types.parameter_value_type._serialize_json(
            value["value_type"]
        )
    if "value" in value:
        import capo_securityhub.types.parameter_value

        out["Value"] = capo_securityhub.types.parameter_value._serialize_json(
            value["value"]
        )
    return out


def _deserialize_json(data: dict) -> ParameterConfiguration:
    out: ParameterConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("ValueType") is not None:
        import capo_securityhub.types.parameter_value_type

        out["value_type"] = (
            capo_securityhub.types.parameter_value_type._deserialize_json(
                data["ValueType"]
            )
        )
    if data.get("Value") is not None:
        import capo_securityhub.types.parameter_value

        out["value"] = capo_securityhub.types.parameter_value._deserialize_json(
            data["Value"]
        )
    return out
