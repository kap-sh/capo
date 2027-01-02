"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ShareInvitationSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.share_invitation_summary

ShareInvitationSummaries: TypeAlias = list[
    "capo_wellarchitected.types.share_invitation_summary.ShareInvitationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ShareInvitationSummaries:
    import capo_wellarchitected.types.share_invitation_summary

    out: ShareInvitationSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_wellarchitected.types.share_invitation_summary._deserialize_json(item)
        )
    return out
