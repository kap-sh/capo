"""Generated from Smithy shape ``com.amazonaws.qbusiness#DocumentAclUser``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.membership_type
    import capo_qbusiness.types.string


class DocumentAclUser(TypedDict, closed=True):
    id: NotRequired["capo_qbusiness.types.string.String"]
    """<p>The unique identifier of the user in the document's ACL. This is used to identify the user when applying access rules.</p>"""
    type: NotRequired["capo_qbusiness.types.membership_type.MembershipType"]
    """<p>The type of the user. This indicates the scope of the user's applicability in access control.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DocumentAclUser:
    out: DocumentAclUser = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("type") is not None:
        import capo_qbusiness.types.membership_type

        out["type"] = capo_qbusiness.types.membership_type._deserialize_json(
            data["type"]
        )
    return out
