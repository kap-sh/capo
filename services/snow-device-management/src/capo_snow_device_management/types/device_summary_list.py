"""Generated from Smithy shape ``com.amazonaws.snowdevicemanagement#DeviceSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_snow_device_management.types.device_summary

DeviceSummaryList: TypeAlias = list[
    "capo_snow_device_management.types.device_summary.DeviceSummary"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> DeviceSummaryList:
    import capo_snow_device_management.types.device_summary

    out: DeviceSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_snow_device_management.types.device_summary.deserialize_json(item)
        )
    return out
