"""Generated from Smithy shape ``com.amazonaws.securityhub#MapFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.map_filter

MapFilterList: TypeAlias = list["capo_securityhub.types.map_filter.MapFilter"]


# --- restJson1 ser/de ---
def _serialize_json(value: MapFilterList) -> list:
    import capo_securityhub.types.map_filter

    out: list = []
    for item in value:
        out.append(capo_securityhub.types.map_filter._serialize_json(item))
    return out


def _deserialize_json(data: list) -> MapFilterList:
    import capo_securityhub.types.map_filter

    out: MapFilterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityhub.types.map_filter._deserialize_json(item))
    return out
