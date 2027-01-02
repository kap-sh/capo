"""Generated from Smithy shape ``com.amazonaws.ec2#GetSecurityGroupsForVpcResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.security_group_for_vpc_list
    import capo_ec2.types.string


class GetSecurityGroupsForVpcResult(TypedDict, closed=True):
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to include in another request to get the next page of items. This value is <code>null</code> when there are no more items to return.</p>"""
    security_group_for_vpcs: NotRequired[
        "capo_ec2.types.security_group_for_vpc_list.SecurityGroupForVpcList"
    ]
    """<p>The security group that can be used by interfaces in the VPC.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> GetSecurityGroupsForVpcResult:
    out: GetSecurityGroupsForVpcResult = {}  # type: ignore[typeddict-item]
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    child_security_group_for_vpcs = el.find("securityGroupForVpcSet")
    if child_security_group_for_vpcs is not None:
        import capo_ec2.types.security_group_for_vpc_list

        out["security_group_for_vpcs"] = (
            capo_ec2.types.security_group_for_vpc_list._deserialize_ec2_query(
                child_security_group_for_vpcs
            )
        )
    return out
