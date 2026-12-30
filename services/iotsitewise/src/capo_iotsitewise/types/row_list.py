"""Generated from Smithy shape ``com.amazonaws.iotsitewise#RowList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.result

RowList: TypeAlias = list["capo_iotsitewise.types.result.Result"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> RowList:
    import capo_iotsitewise.types.result

    out: RowList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iotsitewise.types.result.deserialize_json(item))
    return out
