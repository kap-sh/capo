"""Generated from Smithy shape ``com.amazonaws.mgn#ExportErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.export_task_error

ExportErrors: TypeAlias = list["capo_mgn.types.export_task_error.ExportTaskError"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ExportErrors:
    import capo_mgn.types.export_task_error

    out: ExportErrors = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mgn.types.export_task_error._deserialize_json(item))
    return out
