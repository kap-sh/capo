"""Generated from Smithy shape ``com.amazonaws.cleanrooms#DeleteMembershipInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cleanrooms.types.membership_identifier


class DeleteMembershipInput(TypedDict, closed=True):
    membership_identifier: (
        "capo_cleanrooms.types.membership_identifier.MembershipIdentifier"
    )
    """<p>The identifier for a membership resource.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteMembershipInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteMembershipInput:
    out: DeleteMembershipInput = {}  # type: ignore[typeddict-item]
    if data.get("membershipIdentifier") is not None:
        out["membership_identifier"] = data["membershipIdentifier"]
    else:
        out["membership_identifier"] = ""
    return out
