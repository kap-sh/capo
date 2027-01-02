"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#ThemeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifyuibuilder.types.theme

ThemeList: TypeAlias = list["capo_amplifyuibuilder.types.theme.Theme"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ThemeList:
    import capo_amplifyuibuilder.types.theme

    out: ThemeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_amplifyuibuilder.types.theme._deserialize_json(item))
    return out
