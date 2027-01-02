"""Generated from Smithy shape ``com.amazonaws.cloudextensions#ProfileEntrySummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudextensions.types.profile_entry_summary

ProfileEntrySummaries: TypeAlias = list[
    "capo_cloudextensions.types.profile_entry_summary.ProfileEntrySummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ProfileEntrySummaries:
    import capo_cloudextensions.types.profile_entry_summary

    out: ProfileEntrySummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudextensions.types.profile_entry_summary._deserialize_json(item)
        )
    return out
