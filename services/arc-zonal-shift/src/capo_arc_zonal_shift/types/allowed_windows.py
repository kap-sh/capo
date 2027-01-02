"""Generated from Smithy shape ``com.amazonaws.arczonalshift#AllowedWindows``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_arc_zonal_shift.types.allowed_window

AllowedWindows: TypeAlias = list[
    "capo_arc_zonal_shift.types.allowed_window.AllowedWindow"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AllowedWindows) -> list:
    return list(value)


def _deserialize_json(data: list) -> AllowedWindows:
    return [item for item in data if item is not None]
