"""Generated from Smithy shape ``com.amazonaws.inspector2#EvidenceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.evidence

EvidenceList: TypeAlias = list["capo_inspector2.types.evidence.Evidence"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EvidenceList:
    import capo_inspector2.types.evidence

    out: EvidenceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_inspector2.types.evidence._deserialize_json(item))
    return out
