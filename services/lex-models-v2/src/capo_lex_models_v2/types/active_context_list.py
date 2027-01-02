"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#ActiveContextList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.active_context

ActiveContextList: TypeAlias = list[
    "capo_lex_models_v2.types.active_context.ActiveContext"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ActiveContextList:
    import capo_lex_models_v2.types.active_context

    out: ActiveContextList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lex_models_v2.types.active_context._deserialize_json(item))
    return out
