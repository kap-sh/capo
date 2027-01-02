"""Generated from Smithy shape ``com.amazonaws.iot#CheckCustomConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.config_name
    import capo_iot.types.config_value

CheckCustomConfiguration: TypeAlias = dict[
    "capo_iot.types.config_name.ConfigName", "capo_iot.types.config_value.ConfigValue"
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: CheckCustomConfiguration) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_iot.types.config_name

        out[capo_iot.types.config_name._serialize_json(key)] = value
    return out


def _deserialize_json(data: dict) -> CheckCustomConfiguration:
    out: CheckCustomConfiguration = {}
    for key, value in data.items():
        import capo_iot.types.config_name

        if value is None:
            continue
        out[capo_iot.types.config_name._deserialize_json(key)] = value
    return out
