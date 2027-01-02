"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfInputDeviceSettings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.input_device_settings

__listOfInputDeviceSettings: TypeAlias = list[
    "capo_medialive.types.input_device_settings.InputDeviceSettings"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfInputDeviceSettings) -> list:
    import capo_medialive.types.input_device_settings

    out: list = []
    for item in value:
        out.append(capo_medialive.types.input_device_settings._serialize_json(item))
    return out


def _deserialize_json(data: list) -> __listOfInputDeviceSettings:
    import capo_medialive.types.input_device_settings

    out: __listOfInputDeviceSettings = []
    for item in data:
        if item is None:
            continue
        out.append(capo_medialive.types.input_device_settings._deserialize_json(item))
    return out
