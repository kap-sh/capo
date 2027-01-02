"""Generated from Smithy shape ``com.amazonaws.deadline#StepAmountCapabilities``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.step_amount_capability

StepAmountCapabilities: TypeAlias = list[
    "capo_deadline.types.step_amount_capability.StepAmountCapability"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> StepAmountCapabilities:
    import capo_deadline.types.step_amount_capability

    out: StepAmountCapabilities = []
    for item in data:
        if item is None:
            continue
        out.append(capo_deadline.types.step_amount_capability._deserialize_json(item))
    return out
