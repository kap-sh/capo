"""Generated from Smithy shape ``com.amazonaws.datazone#ProjectMembers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.project_member

ProjectMembers: TypeAlias = list["capo_datazone.types.project_member.ProjectMember"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ProjectMembers:
    import capo_datazone.types.project_member

    out: ProjectMembers = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datazone.types.project_member._deserialize_json(item))
    return out
