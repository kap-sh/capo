"""Generated from Smithy shape ``com.amazonaws.inspector2#PortRangeFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.port_range_filter

PortRangeFilterList: TypeAlias = list[
    "capo_inspector2.types.port_range_filter.PortRangeFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: PortRangeFilterList) -> list:
    import capo_inspector2.types.port_range_filter

    out: list = []
    for item in value:
        out.append(capo_inspector2.types.port_range_filter._serialize_json(item))
    return out


def _deserialize_json(data: list) -> PortRangeFilterList:
    import capo_inspector2.types.port_range_filter

    out: PortRangeFilterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_inspector2.types.port_range_filter._deserialize_json(item))
    return out
