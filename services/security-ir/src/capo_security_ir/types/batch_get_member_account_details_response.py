"""Generated from Smithy shape ``com.amazonaws.securityir#BatchGetMemberAccountDetailsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_security_ir.types.get_membership_account_detail_errors
    import capo_security_ir.types.get_membership_account_detail_items


class BatchGetMemberAccountDetailsResponse(TypedDict, closed=True):
    items: NotRequired[
        "capo_security_ir.types.get_membership_account_detail_items.GetMembershipAccountDetailItems"
    ]
    """<p>The response element providing responses for requests to GetMembershipAccountDetails.</p>"""
    errors: NotRequired[
        "capo_security_ir.types.get_membership_account_detail_errors.GetMembershipAccountDetailErrors"
    ]
    """<p>The response element providing error messages for requests to GetMembershipAccountDetails.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchGetMemberAccountDetailsResponse:
    out: BatchGetMemberAccountDetailsResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_security_ir.types.get_membership_account_detail_items

        out["items"] = (
            capo_security_ir.types.get_membership_account_detail_items._deserialize_json(
                data["items"]
            )
        )
    if data.get("errors") is not None:
        import capo_security_ir.types.get_membership_account_detail_errors

        out["errors"] = (
            capo_security_ir.types.get_membership_account_detail_errors._deserialize_json(
                data["errors"]
            )
        )
    return out
