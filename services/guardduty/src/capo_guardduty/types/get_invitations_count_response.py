"""Generated from Smithy shape ``com.amazonaws.guardduty#GetInvitationsCountResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.integer


class GetInvitationsCountResponse(TypedDict, closed=True):
    invitations_count: NotRequired["capo_guardduty.types.integer.Integer"]
    """<p>The number of received invitations.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetInvitationsCountResponse:
    out: GetInvitationsCountResponse = {}  # type: ignore[typeddict-item]
    if data.get("invitationsCount") is not None:
        out["invitations_count"] = data["invitationsCount"]
    return out
