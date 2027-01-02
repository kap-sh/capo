"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeNatGatewaysResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.nat_gateway_list
    import capo_ec2.types.string


class DescribeNatGatewaysResult(TypedDict, closed=True):
    nat_gateways: NotRequired["capo_ec2.types.nat_gateway_list.NatGatewayList"]
    """<p>Information about the NAT gateways.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to include in another request to get the next page of items. This value is <code>null</code> when there are no more items to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeNatGatewaysResult:
    out: DescribeNatGatewaysResult = {}  # type: ignore[typeddict-item]
    child_nat_gateways = el.find("natGatewaySet")
    if child_nat_gateways is not None:
        import capo_ec2.types.nat_gateway_list

        out["nat_gateways"] = capo_ec2.types.nat_gateway_list._deserialize_ec2_query(
            child_nat_gateways
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
