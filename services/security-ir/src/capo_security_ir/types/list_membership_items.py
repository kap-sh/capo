"""Generated from Smithy shape ``com.amazonaws.securityir#ListMembershipItems``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_security_ir.types.list_membership_item

ListMembershipItems: TypeAlias = list[
    "capo_security_ir.types.list_membership_item.ListMembershipItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListMembershipItems:
    import capo_security_ir.types.list_membership_item

    out: ListMembershipItems = []
    for item in data:
        if item is None:
            continue
        out.append(capo_security_ir.types.list_membership_item._deserialize_json(item))
    return out
