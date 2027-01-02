"""Generated from Smithy shape ``com.amazonaws.guardduty#RepresentativeFindings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.representative_finding

RepresentativeFindings: TypeAlias = list[
    "capo_guardduty.types.representative_finding.RepresentativeFinding"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RepresentativeFindings:
    import capo_guardduty.types.representative_finding

    out: RepresentativeFindings = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.representative_finding._deserialize_json(item))
    return out
