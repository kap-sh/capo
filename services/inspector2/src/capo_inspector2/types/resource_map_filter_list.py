"""Generated from Smithy shape ``com.amazonaws.inspector2#ResourceMapFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.resource_map_filter

ResourceMapFilterList: TypeAlias = list[
    "capo_inspector2.types.resource_map_filter.ResourceMapFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceMapFilterList) -> list:
    import capo_inspector2.types.resource_map_filter

    out: list = []
    for item in value:
        out.append(capo_inspector2.types.resource_map_filter._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ResourceMapFilterList:
    import capo_inspector2.types.resource_map_filter

    out: ResourceMapFilterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_inspector2.types.resource_map_filter._deserialize_json(item))
    return out
