"""Generated from Smithy shape ``com.amazonaws.continuum#DecisionEvidencePage``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_continuum.types.decision_evidence

DecisionEvidencePage: TypeAlias = list[
    "capo_continuum.types.decision_evidence.DecisionEvidence"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DecisionEvidencePage:
    import capo_continuum.types.decision_evidence

    out: DecisionEvidencePage = []
    for item in data:
        if item is None:
            continue
        out.append(capo_continuum.types.decision_evidence._deserialize_json(item))
    return out
