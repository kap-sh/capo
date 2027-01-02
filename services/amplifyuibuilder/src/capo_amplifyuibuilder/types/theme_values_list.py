"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#ThemeValuesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifyuibuilder.types.theme_values

ThemeValuesList: TypeAlias = list[
    "capo_amplifyuibuilder.types.theme_values.ThemeValues"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ThemeValuesList) -> list:
    import capo_amplifyuibuilder.types.theme_values

    out: list = []
    for item in value:
        out.append(capo_amplifyuibuilder.types.theme_values._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ThemeValuesList:
    import capo_amplifyuibuilder.types.theme_values

    out: ThemeValuesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_amplifyuibuilder.types.theme_values._deserialize_json(item))
    return out
