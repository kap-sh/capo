"""Generated from Smithy shape ``com.amazonaws.quicksight#TooltipSheetImageList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.sheet_image

TooltipSheetImageList: TypeAlias = list["capo_quicksight.types.sheet_image.SheetImage"]


# --- restJson1 ser/de ---
def _serialize_json(value: TooltipSheetImageList) -> list:
    import capo_quicksight.types.sheet_image

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.sheet_image._serialize_json(item))
    return out


def _deserialize_json(data: list) -> TooltipSheetImageList:
    import capo_quicksight.types.sheet_image

    out: TooltipSheetImageList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.sheet_image._deserialize_json(item))
    return out


def _redact_sensitive(value: TooltipSheetImageList) -> list[Any]:
    import capo_quicksight.types.sheet_image

    return [capo_quicksight.types.sheet_image._redact_sensitive(item) for item in value]
