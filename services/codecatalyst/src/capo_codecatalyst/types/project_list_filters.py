"""Generated from Smithy shape ``com.amazonaws.codecatalyst#ProjectListFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecatalyst.types.project_list_filter

ProjectListFilters: TypeAlias = list[
    "capo_codecatalyst.types.project_list_filter.ProjectListFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ProjectListFilters) -> list:
    import capo_codecatalyst.types.project_list_filter

    out: list = []
    for item in value:
        out.append(capo_codecatalyst.types.project_list_filter._serialize_json(item))
    return out
