"""Generated from Smithy shape ``com.amazonaws.continuum#ReasoningSteps``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_continuum.types.reasoning_step

ReasoningSteps: TypeAlias = list["capo_continuum.types.reasoning_step.ReasoningStep"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ReasoningSteps:
    import capo_continuum.types.reasoning_step

    out: ReasoningSteps = []
    for item in data:
        if item is None:
            continue
        out.append(capo_continuum.types.reasoning_step._deserialize_json(item))
    return out
