"""Generated from Smithy shape ``com.amazonaws.iot#CommandParameterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.command_parameter

CommandParameterList: TypeAlias = list[
    "capo_iot.types.command_parameter.CommandParameter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CommandParameterList) -> list:
    import capo_iot.types.command_parameter

    out: list = []
    for item in value:
        out.append(capo_iot.types.command_parameter._serialize_json(item))
    return out


def _deserialize_json(data: list) -> CommandParameterList:
    import capo_iot.types.command_parameter

    out: CommandParameterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.command_parameter._deserialize_json(item))
    return out
