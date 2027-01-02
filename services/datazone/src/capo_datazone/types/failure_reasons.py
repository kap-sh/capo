"""Generated from Smithy shape ``com.amazonaws.datazone#FailureReasons``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.project_deletion_error

FailureReasons: TypeAlias = list[
    "capo_datazone.types.project_deletion_error.ProjectDeletionError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FailureReasons:
    import capo_datazone.types.project_deletion_error

    out: FailureReasons = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datazone.types.project_deletion_error._deserialize_json(item))
    return out
