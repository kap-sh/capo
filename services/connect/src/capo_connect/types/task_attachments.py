"""Generated from Smithy shape ``com.amazonaws.connect#TaskAttachments``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.task_attachment

TaskAttachments: TypeAlias = list["capo_connect.types.task_attachment.TaskAttachment"]


# --- restJson1 ser/de ---
def _serialize_json(value: TaskAttachments) -> list:
    import capo_connect.types.task_attachment

    out: list = []
    for item in value:
        out.append(capo_connect.types.task_attachment._serialize_json(item))
    return out
