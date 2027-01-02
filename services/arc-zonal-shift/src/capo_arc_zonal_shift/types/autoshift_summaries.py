"""Generated from Smithy shape ``com.amazonaws.arczonalshift#AutoshiftSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_arc_zonal_shift.types.autoshift_summary

AutoshiftSummaries: TypeAlias = list[
    "capo_arc_zonal_shift.types.autoshift_summary.AutoshiftSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AutoshiftSummaries:
    import capo_arc_zonal_shift.types.autoshift_summary

    out: AutoshiftSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_arc_zonal_shift.types.autoshift_summary._deserialize_json(item))
    return out
