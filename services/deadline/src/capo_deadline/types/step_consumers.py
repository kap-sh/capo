"""Generated from Smithy shape ``com.amazonaws.deadline#StepConsumers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.step_consumer

StepConsumers: TypeAlias = list["capo_deadline.types.step_consumer.StepConsumer"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> StepConsumers:
    import capo_deadline.types.step_consumer

    out: StepConsumers = []
    for item in data:
        if item is None:
            continue
        out.append(capo_deadline.types.step_consumer._deserialize_json(item))
    return out
