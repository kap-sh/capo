"""Generated from Smithy shape ``com.amazonaws.guardduty#Countermeasures``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.countermeasure

Countermeasures: TypeAlias = list["capo_guardduty.types.countermeasure.Countermeasure"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Countermeasures:
    import capo_guardduty.types.countermeasure

    out: Countermeasures = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.countermeasure._deserialize_json(item))
    return out
