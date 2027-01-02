"""Generated from Smithy shape ``com.amazonaws.mgn#ImportList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.import_task

ImportList: TypeAlias = list["capo_mgn.types.import_task.ImportTask"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ImportList:
    import capo_mgn.types.import_task

    out: ImportList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mgn.types.import_task._deserialize_json(item))
    return out


def _redact_sensitive(value: ImportList) -> list[Any]:
    import capo_mgn.types.import_task

    return [capo_mgn.types.import_task._redact_sensitive(item) for item in value]
