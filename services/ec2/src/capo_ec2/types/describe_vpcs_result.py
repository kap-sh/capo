"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeVpcsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string
    import capo_ec2.types.vpc_list


class DescribeVpcsResult(TypedDict, closed=True):
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to include in another request to get the next page of items. This value is <code>null</code> when there are no more items to return.</p>"""
    vpcs: NotRequired["capo_ec2.types.vpc_list.VpcList"]
    """<p>Information about the VPCs.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeVpcsResult:
    out: DescribeVpcsResult = {}  # type: ignore[typeddict-item]
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    child_vpcs = el.find("vpcSet")
    if child_vpcs is not None:
        import capo_ec2.types.vpc_list

        out["vpcs"] = capo_ec2.types.vpc_list._deserialize_ec2_query(child_vpcs)
    return out
