"""Generated from Smithy shape ``com.amazonaws.qbusiness#PrincipalUser``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.membership_type
    import capo_qbusiness.types.read_access_type
    import capo_qbusiness.types.user_id


class PrincipalUser(TypedDict, closed=True):
    id: NotRequired["capo_qbusiness.types.user_id.UserId"]
    """<p> The identifier of the user. </p>"""
    access: "capo_qbusiness.types.read_access_type.ReadAccessType"
    """<p>Provides information about whether to allow or deny access to the principal.</p>"""
    membership_type: NotRequired["capo_qbusiness.types.membership_type.MembershipType"]
    """<p>The type of group.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PrincipalUser) -> dict:
    out: dict = {}
    if "id" in value:
        out["id"] = value["id"]
    import capo_qbusiness.types.read_access_type

    out["access"] = capo_qbusiness.types.read_access_type._serialize_json(
        value["access"]
    )
    if "membership_type" in value:
        import capo_qbusiness.types.membership_type

        out["membershipType"] = capo_qbusiness.types.membership_type._serialize_json(
            value["membership_type"]
        )
    return out
