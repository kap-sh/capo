"""Generated from Smithy shape ``com.amazonaws.wellarchitected#UpdateShareInvitationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.share_invitation_action
    import capo_wellarchitected.types.share_invitation_id


class UpdateShareInvitationInput(TypedDict, closed=True):
    share_invitation_id: (
        "capo_wellarchitected.types.share_invitation_id.ShareInvitationId"
    )
    """<p>The ID assigned to the share invitation.</p>"""
    share_invitation_action: NotRequired[
        "capo_wellarchitected.types.share_invitation_action.ShareInvitationAction"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateShareInvitationInput) -> dict:
    out: dict = {}
    if "share_invitation_action" in value:
        import capo_wellarchitected.types.share_invitation_action

        out["ShareInvitationAction"] = (
            capo_wellarchitected.types.share_invitation_action._serialize_json(
                value["share_invitation_action"]
            )
        )
    return out
