"""Generated from Smithy shape ``com.amazonaws.cloudextensions#ProfileEntrySummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudextensions.types.profile_entry_summary

ProfileEntrySummaries: TypeAlias = list[
    "capo_cloudextensions.types.profile_entry_summary.ProfileEntrySummary"
]


# --- restJson1 ser/de ---
def serialize_json(value: ProfileEntrySummaries) -> list:
    import capo_cloudextensions.types.profile_entry_summary

    out: list = []
    for item in value:
        out.append(
            capo_cloudextensions.types.profile_entry_summary.serialize_json(item)
        )
    return out


def deserialize_json(data: list) -> ProfileEntrySummaries:
    import capo_cloudextensions.types.profile_entry_summary

    out: ProfileEntrySummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudextensions.types.profile_entry_summary.deserialize_json(item)
        )
    return out
