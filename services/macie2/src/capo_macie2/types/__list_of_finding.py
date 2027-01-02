"""Generated from Smithy shape ``com.amazonaws.macie2#__listOfFinding``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_macie2.types.finding

__listOfFinding: TypeAlias = list["capo_macie2.types.finding.Finding"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfFinding:
    import capo_macie2.types.finding

    out: __listOfFinding = []
    for item in data:
        if item is None:
            continue
        out.append(capo_macie2.types.finding._deserialize_json(item))
    return out
