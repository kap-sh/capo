"""Generated from Smithy shape ``com.amazonaws.appconfig#ParameterValueMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appconfig.types.extension_or_parameter_name
    import capo_appconfig.types.string_with_length_between1_and2048

ParameterValueMap: TypeAlias = dict[
    "capo_appconfig.types.extension_or_parameter_name.ExtensionOrParameterName",
    "capo_appconfig.types.string_with_length_between1_and2048.StringWithLengthBetween1And2048",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: ParameterValueMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_json(data: dict) -> ParameterValueMap:
    out: ParameterValueMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
