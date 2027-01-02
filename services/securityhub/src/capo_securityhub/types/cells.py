"""Generated from Smithy shape ``com.amazonaws.securityhub#Cells``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.cell

Cells: TypeAlias = list["capo_securityhub.types.cell.Cell"]


# --- restJson1 ser/de ---
def _serialize_json(value: Cells) -> list:
    import capo_securityhub.types.cell

    out: list = []
    for item in value:
        out.append(capo_securityhub.types.cell._serialize_json(item))
    return out


def _deserialize_json(data: list) -> Cells:
    import capo_securityhub.types.cell

    out: Cells = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityhub.types.cell._deserialize_json(item))
    return out
