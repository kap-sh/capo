"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ProfileShareSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.profile_share_summary

ProfileShareSummaries: TypeAlias = list[
    "capo_wellarchitected.types.profile_share_summary.ProfileShareSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ProfileShareSummaries:
    import capo_wellarchitected.types.profile_share_summary

    out: ProfileShareSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_wellarchitected.types.profile_share_summary._deserialize_json(item)
        )
    return out
