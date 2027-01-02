"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#ConditionalBranches``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.conditional_branch

ConditionalBranches: TypeAlias = list[
    "capo_lex_models_v2.types.conditional_branch.ConditionalBranch"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ConditionalBranches) -> list:
    import capo_lex_models_v2.types.conditional_branch

    out: list = []
    for item in value:
        out.append(capo_lex_models_v2.types.conditional_branch._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ConditionalBranches:
    import capo_lex_models_v2.types.conditional_branch

    out: ConditionalBranches = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lex_models_v2.types.conditional_branch._deserialize_json(item))
    return out
