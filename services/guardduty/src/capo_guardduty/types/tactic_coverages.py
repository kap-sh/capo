"""Generated from Smithy shape ``com.amazonaws.guardduty#TacticCoverages``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.tactic_coverage

TacticCoverages: TypeAlias = list["capo_guardduty.types.tactic_coverage.TacticCoverage"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> TacticCoverages:
    import capo_guardduty.types.tactic_coverage

    out: TacticCoverages = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.tactic_coverage.deserialize_json(item))
    return out
