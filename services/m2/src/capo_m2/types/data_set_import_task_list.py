"""Generated from Smithy shape ``com.amazonaws.m2#DataSetImportTaskList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_m2.types.data_set_import_task

DataSetImportTaskList: TypeAlias = list[
    "capo_m2.types.data_set_import_task.DataSetImportTask"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DataSetImportTaskList:
    import capo_m2.types.data_set_import_task

    out: DataSetImportTaskList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_m2.types.data_set_import_task._deserialize_json(item))
    return out
