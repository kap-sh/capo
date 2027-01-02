"""Generated from Smithy shape ``com.amazonaws.lexruntimev2#ButtonsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_runtime_v2.types.button

ButtonsList: TypeAlias = list["capo_lex_runtime_v2.types.button.Button"]


# --- restJson1 ser/de ---
def _serialize_json(value: ButtonsList) -> list:
    import capo_lex_runtime_v2.types.button

    out: list = []
    for item in value:
        out.append(capo_lex_runtime_v2.types.button._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ButtonsList:
    import capo_lex_runtime_v2.types.button

    out: ButtonsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lex_runtime_v2.types.button._deserialize_json(item))
    return out
