"""Generated from Smithy shape ``com.amazonaws.quicksight#TooltipItemList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.tooltip_item

TooltipItemList: TypeAlias = list["capo_quicksight.types.tooltip_item.TooltipItem"]


# --- restJson1 ser/de ---
def _serialize_json(value: TooltipItemList) -> list:
    import capo_quicksight.types.tooltip_item

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.tooltip_item._serialize_json(item))
    return out


def _deserialize_json(data: list) -> TooltipItemList:
    import capo_quicksight.types.tooltip_item

    out: TooltipItemList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.tooltip_item._deserialize_json(item))
    return out
