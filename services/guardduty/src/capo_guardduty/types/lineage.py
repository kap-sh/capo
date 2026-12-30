"""Generated from Smithy shape ``com.amazonaws.guardduty#Lineage``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.lineage_object

Lineage: TypeAlias = list["capo_guardduty.types.lineage_object.LineageObject"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> Lineage:
    import capo_guardduty.types.lineage_object

    out: Lineage = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.lineage_object.deserialize_json(item))
    return out
