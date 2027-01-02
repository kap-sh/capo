"""Generated from Smithy shape ``com.amazonaws.ram#AcceptResourceShareInvitationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ram.types.resource_share_invitation
    import capo_ram.types.string


class AcceptResourceShareInvitationResponse(TypedDict, closed=True):
    resource_share_invitation: NotRequired[
        "capo_ram.types.resource_share_invitation.ResourceShareInvitation"
    ]
    """<p>An object that contains information about the specified invitation.</p>"""
    client_token: NotRequired["capo_ram.types.string.String"]
    """<p>The idempotency identifier associated with this request. If you want to repeat the same operation in an idempotent manner then you must include this value in the <code>clientToken</code> request parameter of that later call. All other parameters must also have the same values that you used in the first call.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AcceptResourceShareInvitationResponse:
    out: AcceptResourceShareInvitationResponse = {}  # type: ignore[typeddict-item]
    if data.get("resourceShareInvitation") is not None:
        import capo_ram.types.resource_share_invitation

        out["resource_share_invitation"] = (
            capo_ram.types.resource_share_invitation._deserialize_json(
                data["resourceShareInvitation"]
            )
        )
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    return out
