"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#SessionSpecifications``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.session_specification

SessionSpecifications: TypeAlias = list[
    "capo_lex_models_v2.types.session_specification.SessionSpecification"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SessionSpecifications:
    import capo_lex_models_v2.types.session_specification

    out: SessionSpecifications = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lex_models_v2.types.session_specification._deserialize_json(item)
        )
    return out
