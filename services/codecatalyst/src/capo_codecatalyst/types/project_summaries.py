"""Generated from Smithy shape ``com.amazonaws.codecatalyst#ProjectSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecatalyst.types.project_summary

ProjectSummaries: TypeAlias = list[
    "capo_codecatalyst.types.project_summary.ProjectSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ProjectSummaries:
    import capo_codecatalyst.types.project_summary

    out: ProjectSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codecatalyst.types.project_summary._deserialize_json(item))
    return out
