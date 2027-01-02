"""Generated from Smithy shape ``com.amazonaws.deadline#SettingsMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.setting_key
    import capo_deadline.types.setting_value

SettingsMap: TypeAlias = dict[
    "capo_deadline.types.setting_key.SettingKey",
    "capo_deadline.types.setting_value.SettingValue",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: SettingsMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_json(data: dict) -> SettingsMap:
    out: SettingsMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
