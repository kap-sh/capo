"""Generated from Smithy shape ``com.amazonaws.qbusiness#AssociatedGroup``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.group_name
    import capo_qbusiness.types.membership_type


class AssociatedGroup(TypedDict, closed=True):
    name: NotRequired["capo_qbusiness.types.group_name.GroupName"]
    """<p>The name of the group associated with the user. This is used to identify the group in access control decisions.</p>"""
    type: NotRequired["capo_qbusiness.types.membership_type.MembershipType"]
    """<p>The type of the associated group. This indicates the scope of the group's applicability.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssociatedGroup:
    out: AssociatedGroup = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("type") is not None:
        import capo_qbusiness.types.membership_type

        out["type"] = capo_qbusiness.types.membership_type._deserialize_json(
            data["type"]
        )
    return out
