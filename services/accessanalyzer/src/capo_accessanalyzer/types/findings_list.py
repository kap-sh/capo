"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#FindingsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_accessanalyzer.types.finding_summary

FindingsList: TypeAlias = list[
    "capo_accessanalyzer.types.finding_summary.FindingSummary"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> FindingsList:
    import capo_accessanalyzer.types.finding_summary

    out: FindingsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_accessanalyzer.types.finding_summary.deserialize_json(item))
    return out
