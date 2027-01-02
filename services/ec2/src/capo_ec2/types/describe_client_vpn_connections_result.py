"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeClientVpnConnectionsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.client_vpn_connection_set
    import capo_ec2.types.next_token


class DescribeClientVpnConnectionsResult(TypedDict, closed=True):
    connections: NotRequired[
        "capo_ec2.types.client_vpn_connection_set.ClientVpnConnectionSet"
    ]
    """<p>Information about the active and terminated client connections.</p>"""
    next_token: NotRequired["capo_ec2.types.next_token.NextToken"]
    """<p>The token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeClientVpnConnectionsResult:
    out: DescribeClientVpnConnectionsResult = {}  # type: ignore[typeddict-item]
    child_connections = el.find("connections")
    if child_connections is not None:
        import capo_ec2.types.client_vpn_connection_set

        out["connections"] = (
            capo_ec2.types.client_vpn_connection_set._deserialize_ec2_query(
                child_connections
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
