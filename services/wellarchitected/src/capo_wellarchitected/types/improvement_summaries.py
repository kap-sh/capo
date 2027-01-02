"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ImprovementSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.improvement_summary

ImprovementSummaries: TypeAlias = list[
    "capo_wellarchitected.types.improvement_summary.ImprovementSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ImprovementSummaries:
    import capo_wellarchitected.types.improvement_summary

    out: ImprovementSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_wellarchitected.types.improvement_summary._deserialize_json(item)
        )
    return out
