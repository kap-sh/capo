"""Generated from Smithy shape ``com.amazonaws.securityir#GetMembershipRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_security_ir.types.membership_id


class GetMembershipRequest(TypedDict, closed=True):
    membership_id: "capo_security_ir.types.membership_id.MembershipId"
    """<p>Required element for GetMembership to identify the membership ID to query.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetMembershipRequest) -> dict:
    out: dict = {}
    return out
