"""Generated from Smithy shape ``com.amazonaws.quicksight#ThemeAliasList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.theme_alias

ThemeAliasList: TypeAlias = list["capo_quicksight.types.theme_alias.ThemeAlias"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> ThemeAliasList:
    import capo_quicksight.types.theme_alias

    out: ThemeAliasList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.theme_alias.deserialize_json(item))
    return out
