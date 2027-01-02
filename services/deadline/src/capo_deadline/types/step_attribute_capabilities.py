"""Generated from Smithy shape ``com.amazonaws.deadline#StepAttributeCapabilities``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.step_attribute_capability

StepAttributeCapabilities: TypeAlias = list[
    "capo_deadline.types.step_attribute_capability.StepAttributeCapability"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> StepAttributeCapabilities:
    import capo_deadline.types.step_attribute_capability

    out: StepAttributeCapabilities = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_deadline.types.step_attribute_capability._deserialize_json(item)
        )
    return out
