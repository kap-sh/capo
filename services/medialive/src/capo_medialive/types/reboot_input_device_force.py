"""Generated from Smithy shape ``com.amazonaws.medialive#RebootInputDeviceForce``."""

from typing import Literal, TypeAlias

"""Whether or not to force reboot the input device."""
RebootInputDeviceForce: TypeAlias = Literal[
    "NO",
    "YES",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RebootInputDeviceForce) -> str:
    return value
