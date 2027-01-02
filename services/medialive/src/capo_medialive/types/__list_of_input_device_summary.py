"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfInputDeviceSummary``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.input_device_summary

__listOfInputDeviceSummary: TypeAlias = list[
    "capo_medialive.types.input_device_summary.InputDeviceSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfInputDeviceSummary:
    import capo_medialive.types.input_device_summary

    out: __listOfInputDeviceSummary = []
    for item in data:
        if item is None:
            continue
        out.append(capo_medialive.types.input_device_summary._deserialize_json(item))
    return out
