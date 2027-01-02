"""Generated from Smithy shape ``com.amazonaws.arczonalshift#BlockedWindows``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_arc_zonal_shift.types.blocked_window

BlockedWindows: TypeAlias = list[
    "capo_arc_zonal_shift.types.blocked_window.BlockedWindow"
]


# --- restJson1 ser/de ---
def _serialize_json(value: BlockedWindows) -> list:
    return list(value)


def _deserialize_json(data: list) -> BlockedWindows:
    return [item for item in data if item is not None]
