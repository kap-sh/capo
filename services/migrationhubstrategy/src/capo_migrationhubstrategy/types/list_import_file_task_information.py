"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#ListImportFileTaskInformation``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.import_file_task_information

ListImportFileTaskInformation: TypeAlias = list[
    "capo_migrationhubstrategy.types.import_file_task_information.ImportFileTaskInformation"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListImportFileTaskInformation:
    import capo_migrationhubstrategy.types.import_file_task_information

    out: ListImportFileTaskInformation = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_migrationhubstrategy.types.import_file_task_information._deserialize_json(
                item
            )
        )
    return out
