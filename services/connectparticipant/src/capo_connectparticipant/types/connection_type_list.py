"""Generated from Smithy shape ``com.amazonaws.connectparticipant#ConnectionTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connectparticipant.types.connection_type

ConnectionTypeList: TypeAlias = list[
    "capo_connectparticipant.types.connection_type.ConnectionType"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ConnectionTypeList) -> list:
    import capo_connectparticipant.types.connection_type

    out: list = []
    for item in value:
        out.append(capo_connectparticipant.types.connection_type._serialize_json(item))
    return out
