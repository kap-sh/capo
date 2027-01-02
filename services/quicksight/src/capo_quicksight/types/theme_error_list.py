"""Generated from Smithy shape ``com.amazonaws.quicksight#ThemeErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.theme_error

ThemeErrorList: TypeAlias = list["capo_quicksight.types.theme_error.ThemeError"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ThemeErrorList:
    import capo_quicksight.types.theme_error

    out: ThemeErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.theme_error._deserialize_json(item))
    return out
