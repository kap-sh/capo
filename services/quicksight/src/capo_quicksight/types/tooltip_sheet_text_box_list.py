"""Generated from Smithy shape ``com.amazonaws.quicksight#TooltipSheetTextBoxList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.sheet_text_box

TooltipSheetTextBoxList: TypeAlias = list[
    "capo_quicksight.types.sheet_text_box.SheetTextBox"
]


# --- restJson1 ser/de ---
def _serialize_json(value: TooltipSheetTextBoxList) -> list:
    import capo_quicksight.types.sheet_text_box

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.sheet_text_box._serialize_json(item))
    return out


def _deserialize_json(data: list) -> TooltipSheetTextBoxList:
    import capo_quicksight.types.sheet_text_box

    out: TooltipSheetTextBoxList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.sheet_text_box._deserialize_json(item))
    return out
