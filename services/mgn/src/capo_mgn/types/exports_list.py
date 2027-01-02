"""Generated from Smithy shape ``com.amazonaws.mgn#ExportsList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.export_task

ExportsList: TypeAlias = list["capo_mgn.types.export_task.ExportTask"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ExportsList:
    import capo_mgn.types.export_task

    out: ExportsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mgn.types.export_task._deserialize_json(item))
    return out


def _redact_sensitive(value: ExportsList) -> list[Any]:
    import capo_mgn.types.export_task

    return [capo_mgn.types.export_task._redact_sensitive(item) for item in value]
