"""Generated from Smithy shape ``com.amazonaws.qbusiness#DocumentAclGroup``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.group_name
    import capo_qbusiness.types.membership_type


class DocumentAclGroup(TypedDict, closed=True):
    name: NotRequired["capo_qbusiness.types.group_name.GroupName"]
    """<p>The name of the group in the document's ACL. This is used to identify the group when applying access rules.</p>"""
    type: NotRequired["capo_qbusiness.types.membership_type.MembershipType"]
    """<p>The type of the group. This indicates the scope of the group's applicability in access control.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DocumentAclGroup:
    out: DocumentAclGroup = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("type") is not None:
        import capo_qbusiness.types.membership_type

        out["type"] = capo_qbusiness.types.membership_type._deserialize_json(
            data["type"]
        )
    return out
