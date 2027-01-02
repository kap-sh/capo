"""Generated from Smithy shape ``com.amazonaws.networkmanager#ConnectionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.connection

ConnectionList: TypeAlias = list["capo_networkmanager.types.connection.Connection"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ConnectionList:
    import capo_networkmanager.types.connection

    out: ConnectionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_networkmanager.types.connection._deserialize_json(item))
    return out
