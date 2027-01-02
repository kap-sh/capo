"""Generated from Smithy shape ``com.amazonaws.quicksight#SheetList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.sheet

SheetList: TypeAlias = list["capo_quicksight.types.sheet.Sheet"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SheetList:
    import capo_quicksight.types.sheet

    out: SheetList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.sheet._deserialize_json(item))
    return out


def _redact_sensitive(value: SheetList) -> list[Any]:
    import capo_quicksight.types.sheet

    return [capo_quicksight.types.sheet._redact_sensitive(item) for item in value]
