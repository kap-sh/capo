"""Generated from Smithy shape ``com.amazonaws.connect#SnapshotTimesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.timestamp

SnapshotTimesList: TypeAlias = list["capo_connect.types.timestamp.Timestamp"]


# --- restJson1 ser/de ---
def _serialize_json(value: SnapshotTimesList) -> list:
    import capo_connect.types.timestamp

    out: list = []
    for item in value:
        out.append(capo_connect.types.timestamp._serialize_json(item))
    return out
