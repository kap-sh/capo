"""Generated from Smithy shape ``com.amazonaws.mediatailor#DashNodeFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediatailor.types.dash_node_filter

DashNodeFilterList: TypeAlias = list[
    "capo_mediatailor.types.dash_node_filter.DashNodeFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DashNodeFilterList) -> list:
    import capo_mediatailor.types.dash_node_filter

    out: list = []
    for item in value:
        out.append(capo_mediatailor.types.dash_node_filter._serialize_json(item))
    return out


def _deserialize_json(data: list) -> DashNodeFilterList:
    import capo_mediatailor.types.dash_node_filter

    out: DashNodeFilterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediatailor.types.dash_node_filter._deserialize_json(item))
    return out
