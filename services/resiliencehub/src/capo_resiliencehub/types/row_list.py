"""Generated from Smithy shape ``com.amazonaws.resiliencehub#RowList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehub.types.row

RowList: TypeAlias = list["capo_resiliencehub.types.row.Row"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RowList:
    import capo_resiliencehub.types.row

    out: RowList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_resiliencehub.types.row._deserialize_json(item))
    return out
