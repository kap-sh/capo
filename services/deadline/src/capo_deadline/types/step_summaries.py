"""Generated from Smithy shape ``com.amazonaws.deadline#StepSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.step_summary

StepSummaries: TypeAlias = list["capo_deadline.types.step_summary.StepSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> StepSummaries:
    import capo_deadline.types.step_summary

    out: StepSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_deadline.types.step_summary._deserialize_json(item))
    return out
