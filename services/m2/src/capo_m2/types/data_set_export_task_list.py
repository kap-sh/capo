"""Generated from Smithy shape ``com.amazonaws.m2#DataSetExportTaskList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_m2.types.data_set_export_task

DataSetExportTaskList: TypeAlias = list[
    "capo_m2.types.data_set_export_task.DataSetExportTask"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DataSetExportTaskList:
    import capo_m2.types.data_set_export_task

    out: DataSetExportTaskList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_m2.types.data_set_export_task._deserialize_json(item))
    return out
