"""Generated from Smithy shape ``com.amazonaws.wellarchitected#CheckSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.check_summary

CheckSummaries: TypeAlias = list[
    "capo_wellarchitected.types.check_summary.CheckSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CheckSummaries:
    import capo_wellarchitected.types.check_summary

    out: CheckSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wellarchitected.types.check_summary._deserialize_json(item))
    return out
