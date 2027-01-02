"""Generated from Smithy shape ``com.amazonaws.amplifygen3#ConnectionTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.connection_type

ConnectionTypeList: TypeAlias = list[
    "capo_amplifygen3.types.connection_type.ConnectionType"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ConnectionTypeList:
    import capo_amplifygen3.types.connection_type

    out: ConnectionTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_amplifygen3.types.connection_type._deserialize_json(item))
    return out
