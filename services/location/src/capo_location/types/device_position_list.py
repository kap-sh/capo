"""Generated from Smithy shape ``com.amazonaws.location#DevicePositionList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_location.types.device_position

DevicePositionList: TypeAlias = list[
    "capo_location.types.device_position.DevicePosition"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DevicePositionList:
    import capo_location.types.device_position

    out: DevicePositionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_location.types.device_position._deserialize_json(item))
    return out


def _redact_sensitive(value: DevicePositionList) -> list[Any]:
    import capo_location.types.device_position

    return [
        capo_location.types.device_position._redact_sensitive(item) for item in value
    ]
