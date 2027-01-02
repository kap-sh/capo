"""Generated from Smithy shape ``com.amazonaws.guardduty#CorrelatedFindings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.correlated_finding

CorrelatedFindings: TypeAlias = list[
    "capo_guardduty.types.correlated_finding.CorrelatedFinding"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CorrelatedFindings:
    import capo_guardduty.types.correlated_finding

    out: CorrelatedFindings = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.correlated_finding._deserialize_json(item))
    return out
