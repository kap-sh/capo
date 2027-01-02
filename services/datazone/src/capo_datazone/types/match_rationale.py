"""Generated from Smithy shape ``com.amazonaws.datazone#MatchRationale``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.match_rationale_item

MatchRationale: TypeAlias = list[
    "capo_datazone.types.match_rationale_item.MatchRationaleItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MatchRationale:
    import capo_datazone.types.match_rationale_item

    out: MatchRationale = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datazone.types.match_rationale_item._deserialize_json(item))
    return out
