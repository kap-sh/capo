"""Generated from Smithy shape ``com.amazonaws.iotsitewise#ProjectSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.project_summary

ProjectSummaries: TypeAlias = list[
    "capo_iotsitewise.types.project_summary.ProjectSummary"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> ProjectSummaries:
    import capo_iotsitewise.types.project_summary

    out: ProjectSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iotsitewise.types.project_summary.deserialize_json(item))
    return out
