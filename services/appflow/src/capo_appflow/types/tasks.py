"""Generated from Smithy shape ``com.amazonaws.appflow#Tasks``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appflow.types.task

Tasks: TypeAlias = list["capo_appflow.types.task.Task"]


# --- restJson1 ser/de ---
def _serialize_json(value: Tasks) -> list:
    import capo_appflow.types.task

    out: list = []
    for item in value:
        out.append(capo_appflow.types.task._serialize_json(item))
    return out


def _deserialize_json(data: list) -> Tasks:
    import capo_appflow.types.task

    out: Tasks = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appflow.types.task._deserialize_json(item))
    return out
