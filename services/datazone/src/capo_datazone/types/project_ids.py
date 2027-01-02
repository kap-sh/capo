"""Generated from Smithy shape ``com.amazonaws.datazone#ProjectIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.project_id

ProjectIds: TypeAlias = list["capo_datazone.types.project_id.ProjectId"]


# --- restJson1 ser/de ---
def _serialize_json(value: ProjectIds) -> list:
    return list(value)
