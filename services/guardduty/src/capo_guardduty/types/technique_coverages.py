"""Generated from Smithy shape ``com.amazonaws.guardduty#TechniqueCoverages``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.technique_coverage

TechniqueCoverages: TypeAlias = list[
    "capo_guardduty.types.technique_coverage.TechniqueCoverage"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TechniqueCoverages:
    import capo_guardduty.types.technique_coverage

    out: TechniqueCoverages = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.technique_coverage._deserialize_json(item))
    return out
