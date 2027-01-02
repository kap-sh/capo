"""Generated from Smithy shape ``com.amazonaws.iotsitewise#Rows``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.row

Rows: TypeAlias = list["capo_iotsitewise.types.row.Row"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Rows:
    import capo_iotsitewise.types.row

    out: Rows = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iotsitewise.types.row._deserialize_json(item))
    return out
