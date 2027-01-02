"""Generated from Smithy shape ``com.amazonaws.ioteventsdata#VariableDefinitions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_events_data.types.variable_definition

VariableDefinitions: TypeAlias = list[
    "capo_iot_events_data.types.variable_definition.VariableDefinition"
]


# --- restJson1 ser/de ---
def _serialize_json(value: VariableDefinitions) -> list:
    import capo_iot_events_data.types.variable_definition

    out: list = []
    for item in value:
        out.append(capo_iot_events_data.types.variable_definition._serialize_json(item))
    return out
