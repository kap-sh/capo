"""Generated from Smithy shape ``com.amazonaws.iot#CommandExecutionParameterMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.command_parameter_name
    import capo_iot.types.command_parameter_value

CommandExecutionParameterMap: TypeAlias = dict[
    "capo_iot.types.command_parameter_name.CommandParameterName",
    "capo_iot.types.command_parameter_value.CommandParameterValue",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CommandExecutionParameterMap:
    out: CommandExecutionParameterMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_iot.types.command_parameter_value

        out[key] = capo_iot.types.command_parameter_value._deserialize_json(value)
    return out
