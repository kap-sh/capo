"""Generated from Smithy shape ``com.amazonaws.mgn#ImportErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.import_task_error

ImportErrors: TypeAlias = list["capo_mgn.types.import_task_error.ImportTaskError"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ImportErrors:
    import capo_mgn.types.import_task_error

    out: ImportErrors = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mgn.types.import_task_error._deserialize_json(item))
    return out
