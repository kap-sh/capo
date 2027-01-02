"""Generated from Smithy shape ``com.amazonaws.lexruntimev2#RuntimeHintValuesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_runtime_v2.types.runtime_hint_value

RuntimeHintValuesList: TypeAlias = list[
    "capo_lex_runtime_v2.types.runtime_hint_value.RuntimeHintValue"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RuntimeHintValuesList) -> list:
    import capo_lex_runtime_v2.types.runtime_hint_value

    out: list = []
    for item in value:
        out.append(capo_lex_runtime_v2.types.runtime_hint_value._serialize_json(item))
    return out


def _deserialize_json(data: list) -> RuntimeHintValuesList:
    import capo_lex_runtime_v2.types.runtime_hint_value

    out: RuntimeHintValuesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lex_runtime_v2.types.runtime_hint_value._deserialize_json(item))
    return out
