"""Generated from Smithy shape ``com.amazonaws.lexruntimeservice#listOfButtons``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_runtime_service.types.button

listOfButtons: TypeAlias = list["capo_lex_runtime_service.types.button.Button"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> listOfButtons:
    import capo_lex_runtime_service.types.button

    out: listOfButtons = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lex_runtime_service.types.button._deserialize_json(item))
    return out
