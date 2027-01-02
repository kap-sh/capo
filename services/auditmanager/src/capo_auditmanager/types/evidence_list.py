"""Generated from Smithy shape ``com.amazonaws.auditmanager#EvidenceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_auditmanager.types.evidence

EvidenceList: TypeAlias = list["capo_auditmanager.types.evidence.Evidence"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EvidenceList:
    import capo_auditmanager.types.evidence

    out: EvidenceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_auditmanager.types.evidence._deserialize_json(item))
    return out
