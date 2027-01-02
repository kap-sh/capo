"""Generated from Smithy shape ``com.amazonaws.resourceexplorer2#RegionStatusList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_resource_explorer_2.types.region_status

RegionStatusList: TypeAlias = list[
    "capo_resource_explorer_2.types.region_status.RegionStatus"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RegionStatusList:
    import capo_resource_explorer_2.types.region_status

    out: RegionStatusList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_resource_explorer_2.types.region_status._deserialize_json(item))
    return out


def _redact_sensitive(value: RegionStatusList) -> list[Any]:
    import capo_resource_explorer_2.types.region_status

    return [
        capo_resource_explorer_2.types.region_status._redact_sensitive(item)
        for item in value
    ]
