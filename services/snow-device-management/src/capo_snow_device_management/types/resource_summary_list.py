"""Generated from Smithy shape ``com.amazonaws.snowdevicemanagement#ResourceSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_snow_device_management.types.resource_summary

ResourceSummaryList: TypeAlias = list[
    "capo_snow_device_management.types.resource_summary.ResourceSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ResourceSummaryList:
    import capo_snow_device_management.types.resource_summary

    out: ResourceSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_snow_device_management.types.resource_summary._deserialize_json(item)
        )
    return out
