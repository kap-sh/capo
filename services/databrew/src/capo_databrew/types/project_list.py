"""Generated from Smithy shape ``com.amazonaws.databrew#ProjectList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_databrew.types.project

ProjectList: TypeAlias = list["capo_databrew.types.project.Project"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ProjectList:
    import capo_databrew.types.project

    out: ProjectList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_databrew.types.project._deserialize_json(item))
    return out
