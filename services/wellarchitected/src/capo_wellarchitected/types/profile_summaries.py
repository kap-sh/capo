"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ProfileSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.profile_summary

ProfileSummaries: TypeAlias = list[
    "capo_wellarchitected.types.profile_summary.ProfileSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ProfileSummaries:
    import capo_wellarchitected.types.profile_summary

    out: ProfileSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wellarchitected.types.profile_summary._deserialize_json(item))
    return out
