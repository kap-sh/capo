"""Generated from Smithy shape ``com.amazonaws.iotsitewise#ExecutionSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.execution_summary

ExecutionSummaries: TypeAlias = list[
    "capo_iotsitewise.types.execution_summary.ExecutionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ExecutionSummaries:
    import capo_iotsitewise.types.execution_summary

    out: ExecutionSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iotsitewise.types.execution_summary._deserialize_json(item))
    return out
