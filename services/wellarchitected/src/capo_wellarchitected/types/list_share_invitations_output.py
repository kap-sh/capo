"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ListShareInvitationsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.next_token
    import capo_wellarchitected.types.share_invitation_summaries


class ListShareInvitationsOutput(TypedDict, closed=True):
    share_invitation_summaries: NotRequired[
        "capo_wellarchitected.types.share_invitation_summaries.ShareInvitationSummaries"
    ]
    """<p>List of share invitation summaries in a workload.</p>"""
    next_token: NotRequired["capo_wellarchitected.types.next_token.NextToken"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListShareInvitationsOutput:
    out: ListShareInvitationsOutput = {}  # type: ignore[typeddict-item]
    if data.get("ShareInvitationSummaries") is not None:
        import capo_wellarchitected.types.share_invitation_summaries

        out["share_invitation_summaries"] = (
            capo_wellarchitected.types.share_invitation_summaries._deserialize_json(
                data["ShareInvitationSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
