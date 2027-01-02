"""Generated from Smithy shape ``com.amazonaws.cleanroomsml#ParameterMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanroomsml.types.parameter_name
    import capo_cleanroomsml.types.parameter_value

ParameterMap: TypeAlias = dict[
    "capo_cleanroomsml.types.parameter_name.ParameterName",
    "capo_cleanroomsml.types.parameter_value.ParameterValue",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: ParameterMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_json(data: dict) -> ParameterMap:
    out: ParameterMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
