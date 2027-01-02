"""Generated from Smithy shape ``com.amazonaws.connect#TaskTemplateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.task_template_metadata

TaskTemplateList: TypeAlias = list[
    "capo_connect.types.task_template_metadata.TaskTemplateMetadata"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TaskTemplateList:
    import capo_connect.types.task_template_metadata

    out: TaskTemplateList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.task_template_metadata._deserialize_json(item))
    return out
