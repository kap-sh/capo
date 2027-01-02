"""Generated from Smithy shape ``com.amazonaws.securityir#GetMembershipAccountDetailItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_security_ir.types.aws_account_id
    import capo_security_ir.types.membership_account_relationship_status
    import capo_security_ir.types.membership_account_relationship_type


class GetMembershipAccountDetailItem(TypedDict, closed=True):
    account_id: NotRequired["capo_security_ir.types.aws_account_id.AWSAccountId"]
    """<p/>"""
    relationship_status: NotRequired[
        "capo_security_ir.types.membership_account_relationship_status.MembershipAccountRelationshipStatus"
    ]
    """<p/>"""
    relationship_type: NotRequired[
        "capo_security_ir.types.membership_account_relationship_type.MembershipAccountRelationshipType"
    ]
    """<p/>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetMembershipAccountDetailItem:
    out: GetMembershipAccountDetailItem = {}  # type: ignore[typeddict-item]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("relationshipStatus") is not None:
        import capo_security_ir.types.membership_account_relationship_status

        out["relationship_status"] = (
            capo_security_ir.types.membership_account_relationship_status._deserialize_json(
                data["relationshipStatus"]
            )
        )
    if data.get("relationshipType") is not None:
        import capo_security_ir.types.membership_account_relationship_type

        out["relationship_type"] = (
            capo_security_ir.types.membership_account_relationship_type._deserialize_json(
                data["relationshipType"]
            )
        )
    return out
