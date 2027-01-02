"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeTransitGatewayConnectsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string
    import capo_ec2.types.transit_gateway_connect_list


class DescribeTransitGatewayConnectsResult(TypedDict, closed=True):
    transit_gateway_connects: NotRequired[
        "capo_ec2.types.transit_gateway_connect_list.TransitGatewayConnectList"
    ]
    """<p>Information about the Connect attachments.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeTransitGatewayConnectsResult:
    out: DescribeTransitGatewayConnectsResult = {}  # type: ignore[typeddict-item]
    child_transit_gateway_connects = el.find("transitGatewayConnectSet")
    if child_transit_gateway_connects is not None:
        import capo_ec2.types.transit_gateway_connect_list

        out["transit_gateway_connects"] = (
            capo_ec2.types.transit_gateway_connect_list._deserialize_ec2_query(
                child_transit_gateway_connects
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
