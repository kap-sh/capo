"""Generated from Smithy shape ``com.amazonaws.securityir#GetMembershipAccountDetailErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_security_ir.types.get_membership_account_detail_error

GetMembershipAccountDetailErrors: TypeAlias = list[
    "capo_security_ir.types.get_membership_account_detail_error.GetMembershipAccountDetailError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GetMembershipAccountDetailErrors:
    import capo_security_ir.types.get_membership_account_detail_error

    out: GetMembershipAccountDetailErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_security_ir.types.get_membership_account_detail_error._deserialize_json(
                item
            )
        )
    return out
