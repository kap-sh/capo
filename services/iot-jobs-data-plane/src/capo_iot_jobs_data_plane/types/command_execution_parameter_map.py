"""Generated from Smithy shape ``com.amazonaws.iotjobsdataplane#CommandExecutionParameterMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_jobs_data_plane.types.command_parameter_name
    import capo_iot_jobs_data_plane.types.command_parameter_value

CommandExecutionParameterMap: TypeAlias = dict[
    "capo_iot_jobs_data_plane.types.command_parameter_name.CommandParameterName",
    "capo_iot_jobs_data_plane.types.command_parameter_value.CommandParameterValue",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: CommandExecutionParameterMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_iot_jobs_data_plane.types.command_parameter_value

        out[key] = (
            capo_iot_jobs_data_plane.types.command_parameter_value._serialize_json(
                value
            )
        )
    return out
