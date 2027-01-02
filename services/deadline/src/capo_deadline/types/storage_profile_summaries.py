"""Generated from Smithy shape ``com.amazonaws.deadline#StorageProfileSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.storage_profile_summary

StorageProfileSummaries: TypeAlias = list[
    "capo_deadline.types.storage_profile_summary.StorageProfileSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> StorageProfileSummaries:
    import capo_deadline.types.storage_profile_summary

    out: StorageProfileSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_deadline.types.storage_profile_summary._deserialize_json(item))
    return out
