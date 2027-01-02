"""Generated from Smithy shape ``com.amazonaws.securityhub#GetInvitationsCountResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.integer


class GetInvitationsCountResponse(TypedDict, closed=True):
    invitations_count: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p>The number of all membership invitations sent to this Security Hub CSPM member account, not including the currently accepted invitation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetInvitationsCountResponse:
    out: GetInvitationsCountResponse = {}  # type: ignore[typeddict-item]
    if data.get("InvitationsCount") is not None:
        out["invitations_count"] = data["InvitationsCount"]
    return out
