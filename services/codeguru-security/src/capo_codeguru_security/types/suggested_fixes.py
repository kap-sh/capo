"""Generated from Smithy shape ``com.amazonaws.codegurusecurity#SuggestedFixes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeguru_security.types.suggested_fix

SuggestedFixes: TypeAlias = list[
    "capo_codeguru_security.types.suggested_fix.SuggestedFix"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SuggestedFixes:
    import capo_codeguru_security.types.suggested_fix

    out: SuggestedFixes = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codeguru_security.types.suggested_fix._deserialize_json(item))
    return out
