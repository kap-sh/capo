"""Generated from Smithy shape ``com.amazonaws.datazone#GroupProfileSummaries``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.group_profile_summary

GroupProfileSummaries: TypeAlias = list[
    "capo_datazone.types.group_profile_summary.GroupProfileSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GroupProfileSummaries:
    import capo_datazone.types.group_profile_summary

    out: GroupProfileSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datazone.types.group_profile_summary._deserialize_json(item))
    return out


def _redact_sensitive(value: GroupProfileSummaries) -> list[Any]:
    import capo_datazone.types.group_profile_summary

    return [
        capo_datazone.types.group_profile_summary._redact_sensitive(item)
        for item in value
    ]
