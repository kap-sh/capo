"""Generated from Smithy shape ``com.amazonaws.wellarchitected#MilestoneSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.milestone_summary

MilestoneSummaries: TypeAlias = list[
    "capo_wellarchitected.types.milestone_summary.MilestoneSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MilestoneSummaries:
    import capo_wellarchitected.types.milestone_summary

    out: MilestoneSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wellarchitected.types.milestone_summary._deserialize_json(item))
    return out
