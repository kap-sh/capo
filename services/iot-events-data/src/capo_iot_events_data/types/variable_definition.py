"""Generated from Smithy shape ``com.amazonaws.ioteventsdata#VariableDefinition``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot_events_data.types.variable_name
    import capo_iot_events_data.types.variable_value


class VariableDefinition(TypedDict, closed=True):
    name: "capo_iot_events_data.types.variable_name.VariableName"
    """<p>The name of the variable.</p>"""
    value: "capo_iot_events_data.types.variable_value.VariableValue"
    """<p>The new value of the variable.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: VariableDefinition) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    out["value"] = value["value"]
    return out
