"""Generated from Smithy shape ``com.amazonaws.imagebuilder#LifecycleExecutionResourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_imagebuilder.types.lifecycle_execution_resource

LifecycleExecutionResourceList: TypeAlias = list[
    "capo_imagebuilder.types.lifecycle_execution_resource.LifecycleExecutionResource"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LifecycleExecutionResourceList:
    import capo_imagebuilder.types.lifecycle_execution_resource

    out: LifecycleExecutionResourceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_imagebuilder.types.lifecycle_execution_resource._deserialize_json(item)
        )
    return out
