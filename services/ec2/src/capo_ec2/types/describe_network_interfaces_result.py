"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeNetworkInterfacesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.network_interface_list
    import capo_ec2.types.string


class DescribeNetworkInterfacesResult(TypedDict, closed=True):
    network_interfaces: NotRequired[
        "capo_ec2.types.network_interface_list.NetworkInterfaceList"
    ]
    """<p>Information about the network interfaces.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to include in another request to get the next page of items. This value is <code>null</code> when there are no more items to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeNetworkInterfacesResult:
    out: DescribeNetworkInterfacesResult = {}  # type: ignore[typeddict-item]
    child_network_interfaces = el.find("networkInterfaceSet")
    if child_network_interfaces is not None:
        import capo_ec2.types.network_interface_list

        out["network_interfaces"] = (
            capo_ec2.types.network_interface_list._deserialize_ec2_query(
                child_network_interfaces
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
