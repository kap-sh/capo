"""Generated from Smithy shape ``com.amazonaws.dlm#ResourceLocationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dlm.types.resource_location_values

ResourceLocationList: TypeAlias = list[
    "capo_dlm.types.resource_location_values.ResourceLocationValues"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceLocationList) -> list:
    import capo_dlm.types.resource_location_values

    out: list = []
    for item in value:
        out.append(capo_dlm.types.resource_location_values._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ResourceLocationList:
    import capo_dlm.types.resource_location_values

    out: ResourceLocationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_dlm.types.resource_location_values._deserialize_json(item))
    return out
