"""Generated from Smithy shape ``com.amazonaws.rolesanywhere#SubjectSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rolesanywhere.types.subject_summary

SubjectSummaries: TypeAlias = list[
    "capo_rolesanywhere.types.subject_summary.SubjectSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SubjectSummaries:
    import capo_rolesanywhere.types.subject_summary

    out: SubjectSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_rolesanywhere.types.subject_summary._deserialize_json(item))
    return out
