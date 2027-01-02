"""Generated from Smithy shape ``com.amazonaws.resiliencehub#SortList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehub.types.sort

SortList: TypeAlias = list["capo_resiliencehub.types.sort.Sort"]


# --- restJson1 ser/de ---
def _serialize_json(value: SortList) -> list:
    import capo_resiliencehub.types.sort

    out: list = []
    for item in value:
        out.append(capo_resiliencehub.types.sort._serialize_json(item))
    return out
