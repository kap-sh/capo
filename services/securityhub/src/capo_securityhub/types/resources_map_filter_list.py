"""Generated from Smithy shape ``com.amazonaws.securityhub#ResourcesMapFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.resources_map_filter

ResourcesMapFilterList: TypeAlias = list[
    "capo_securityhub.types.resources_map_filter.ResourcesMapFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ResourcesMapFilterList) -> list:
    import capo_securityhub.types.resources_map_filter

    out: list = []
    for item in value:
        out.append(capo_securityhub.types.resources_map_filter._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ResourcesMapFilterList:
    import capo_securityhub.types.resources_map_filter

    out: ResourcesMapFilterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityhub.types.resources_map_filter._deserialize_json(item))
    return out
