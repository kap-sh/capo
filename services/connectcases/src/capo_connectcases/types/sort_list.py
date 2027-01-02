"""Generated from Smithy shape ``com.amazonaws.connectcases#SortList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connectcases.types.sort

SortList: TypeAlias = list["capo_connectcases.types.sort.Sort"]


# --- restJson1 ser/de ---
def _serialize_json(value: SortList) -> list:
    import capo_connectcases.types.sort

    out: list = []
    for item in value:
        out.append(capo_connectcases.types.sort._serialize_json(item))
    return out
