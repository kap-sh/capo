"""Generated from Smithy shape ``com.amazonaws.guardduty#Attacks``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.attack

Attacks: TypeAlias = list["capo_guardduty.types.attack.Attack"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Attacks:
    import capo_guardduty.types.attack

    out: Attacks = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.attack._deserialize_json(item))
    return out
