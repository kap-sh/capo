"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#FindingsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.finding_summary

FindingsList: TypeAlias = list[
    "capo_resiliencehubv2.types.finding_summary.FindingSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FindingsList:
    import capo_resiliencehubv2.types.finding_summary

    out: FindingsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_resiliencehubv2.types.finding_summary._deserialize_json(item))
    return out
