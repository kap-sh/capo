"""Generated from Smithy shape ``com.amazonaws.macie2#Cells``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_macie2.types.cell

Cells: TypeAlias = list["capo_macie2.types.cell.Cell"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Cells:
    import capo_macie2.types.cell

    out: Cells = []
    for item in data:
        if item is None:
            continue
        out.append(capo_macie2.types.cell._deserialize_json(item))
    return out
