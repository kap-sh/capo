"""Generated from Smithy shape ``com.amazonaws.securityir#ListMembershipItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_security_ir.types.aws_account_id
    import capo_security_ir.types.aws_region
    import capo_security_ir.types.membership_arn
    import capo_security_ir.types.membership_id
    import capo_security_ir.types.membership_status


class ListMembershipItem(TypedDict, closed=True):
    membership_id: "capo_security_ir.types.membership_id.MembershipId"
    """<p/>"""
    account_id: NotRequired["capo_security_ir.types.aws_account_id.AWSAccountId"]
    """<p/>"""
    region: NotRequired["capo_security_ir.types.aws_region.AwsRegion"]
    """<p/>"""
    membership_arn: NotRequired["capo_security_ir.types.membership_arn.MembershipArn"]
    """<p/>"""
    membership_status: NotRequired[
        "capo_security_ir.types.membership_status.MembershipStatus"
    ]
    """<p/>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListMembershipItem:
    out: ListMembershipItem = {}  # type: ignore[typeddict-item]
    if data.get("membershipId") is not None:
        out["membership_id"] = data["membershipId"]
    else:
        out["membership_id"] = ""
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("region") is not None:
        import capo_security_ir.types.aws_region

        out["region"] = capo_security_ir.types.aws_region._deserialize_json(
            data["region"]
        )
    if data.get("membershipArn") is not None:
        out["membership_arn"] = data["membershipArn"]
    if data.get("membershipStatus") is not None:
        import capo_security_ir.types.membership_status

        out["membership_status"] = (
            capo_security_ir.types.membership_status._deserialize_json(
                data["membershipStatus"]
            )
        )
    return out
