"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#Rows``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iottwinmaker.types.row

Rows: TypeAlias = list["capo_iottwinmaker.types.row.Row"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Rows:
    import capo_iottwinmaker.types.row

    out: Rows = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iottwinmaker.types.row._deserialize_json(item))
    return out
