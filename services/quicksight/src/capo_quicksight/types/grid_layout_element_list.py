"""Generated from Smithy shape ``com.amazonaws.quicksight#GridLayoutElementList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.grid_layout_element

GridLayoutElementList: TypeAlias = list[
    "capo_quicksight.types.grid_layout_element.GridLayoutElement"
]


# --- restJson1 ser/de ---
def _serialize_json(value: GridLayoutElementList) -> list:
    import capo_quicksight.types.grid_layout_element

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.grid_layout_element._serialize_json(item))
    return out


def _deserialize_json(data: list) -> GridLayoutElementList:
    import capo_quicksight.types.grid_layout_element

    out: GridLayoutElementList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.grid_layout_element._deserialize_json(item))
    return out
