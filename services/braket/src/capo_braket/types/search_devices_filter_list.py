"""Generated from Smithy shape ``com.amazonaws.braket#SearchDevicesFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_braket.types.search_devices_filter

SearchDevicesFilterList: TypeAlias = list[
    "capo_braket.types.search_devices_filter.SearchDevicesFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SearchDevicesFilterList) -> list:
    import capo_braket.types.search_devices_filter

    out: list = []
    for item in value:
        out.append(capo_braket.types.search_devices_filter._serialize_json(item))
    return out
