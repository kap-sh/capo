"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#PrincipalList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.principal

PrincipalList: TypeAlias = list["capo_lex_models_v2.types.principal.Principal"]


# --- restJson1 ser/de ---
def _serialize_json(value: PrincipalList) -> list:
    import capo_lex_models_v2.types.principal

    out: list = []
    for item in value:
        out.append(capo_lex_models_v2.types.principal._serialize_json(item))
    return out
