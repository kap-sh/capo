"""Generated from Smithy shape ``com.amazonaws.imagebuilder#LifecycleExecutionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_imagebuilder.types.lifecycle_execution

LifecycleExecutionsList: TypeAlias = list[
    "capo_imagebuilder.types.lifecycle_execution.LifecycleExecution"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LifecycleExecutionsList:
    import capo_imagebuilder.types.lifecycle_execution

    out: LifecycleExecutionsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_imagebuilder.types.lifecycle_execution._deserialize_json(item))
    return out
