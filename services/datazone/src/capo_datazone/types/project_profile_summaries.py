"""Generated from Smithy shape ``com.amazonaws.datazone#ProjectProfileSummaries``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.project_profile_summary

ProjectProfileSummaries: TypeAlias = list[
    "capo_datazone.types.project_profile_summary.ProjectProfileSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ProjectProfileSummaries:
    import capo_datazone.types.project_profile_summary

    out: ProjectProfileSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datazone.types.project_profile_summary._deserialize_json(item))
    return out


def _redact_sensitive(value: ProjectProfileSummaries) -> list[Any]:
    import capo_datazone.types.project_profile_summary

    return [
        capo_datazone.types.project_profile_summary._redact_sensitive(item)
        for item in value
    ]
