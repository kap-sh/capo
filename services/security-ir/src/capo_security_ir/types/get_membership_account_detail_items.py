"""Generated from Smithy shape ``com.amazonaws.securityir#GetMembershipAccountDetailItems``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_security_ir.types.get_membership_account_detail_item

GetMembershipAccountDetailItems: TypeAlias = list[
    "capo_security_ir.types.get_membership_account_detail_item.GetMembershipAccountDetailItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GetMembershipAccountDetailItems:
    import capo_security_ir.types.get_membership_account_detail_item

    out: GetMembershipAccountDetailItems = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_security_ir.types.get_membership_account_detail_item._deserialize_json(
                item
            )
        )
    return out
