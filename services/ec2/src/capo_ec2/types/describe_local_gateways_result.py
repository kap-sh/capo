"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeLocalGatewaysResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.local_gateway_set
    import capo_ec2.types.string


class DescribeLocalGatewaysResult(TypedDict, closed=True):
    local_gateways: NotRequired["capo_ec2.types.local_gateway_set.LocalGatewaySet"]
    """<p>Information about the local gateways.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeLocalGatewaysResult:
    out: DescribeLocalGatewaysResult = {}  # type: ignore[typeddict-item]
    child_local_gateways = el.find("localGatewaySet")
    if child_local_gateways is not None:
        import capo_ec2.types.local_gateway_set

        out["local_gateways"] = capo_ec2.types.local_gateway_set._deserialize_ec2_query(
            child_local_gateways
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
