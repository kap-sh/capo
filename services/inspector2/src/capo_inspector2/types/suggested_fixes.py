"""Generated from Smithy shape ``com.amazonaws.inspector2#SuggestedFixes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.suggested_fix

SuggestedFixes: TypeAlias = list["capo_inspector2.types.suggested_fix.SuggestedFix"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> SuggestedFixes:
    import capo_inspector2.types.suggested_fix

    out: SuggestedFixes = []
    for item in data:
        if item is None:
            continue
        out.append(capo_inspector2.types.suggested_fix.deserialize_json(item))
    return out
