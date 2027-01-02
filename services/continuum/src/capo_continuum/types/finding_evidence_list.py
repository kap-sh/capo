"""Generated from Smithy shape ``com.amazonaws.continuum#FindingEvidenceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_continuum.types.finding_evidence

FindingEvidenceList: TypeAlias = list[
    "capo_continuum.types.finding_evidence.FindingEvidence"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FindingEvidenceList:
    import capo_continuum.types.finding_evidence

    out: FindingEvidenceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_continuum.types.finding_evidence._deserialize_json(item))
    return out
