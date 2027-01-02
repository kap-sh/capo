"""Generated from Smithy shape ``com.amazonaws.continuum#CodeFindingSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_continuum.types.finding_summary

CodeFindingSummaries: TypeAlias = list[
    "capo_continuum.types.finding_summary.FindingSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CodeFindingSummaries:
    import capo_continuum.types.finding_summary

    out: CodeFindingSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_continuum.types.finding_summary._deserialize_json(item))
    return out
