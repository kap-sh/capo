"""Generated from Smithy shape ``com.amazonaws.quicksight#FontList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.font

FontList: TypeAlias = list["capo_quicksight.types.font.Font"]


# --- restJson1 ser/de ---
def _serialize_json(value: FontList) -> list:
    import capo_quicksight.types.font

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.font._serialize_json(item))
    return out


def _deserialize_json(data: list) -> FontList:
    import capo_quicksight.types.font

    out: FontList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.font._deserialize_json(item))
    return out
