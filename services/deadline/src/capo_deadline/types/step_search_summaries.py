"""Generated from Smithy shape ``com.amazonaws.deadline#StepSearchSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.step_search_summary

StepSearchSummaries: TypeAlias = list[
    "capo_deadline.types.step_search_summary.StepSearchSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> StepSearchSummaries:
    import capo_deadline.types.step_search_summary

    out: StepSearchSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_deadline.types.step_search_summary._deserialize_json(item))
    return out
