"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeServiceLinkVirtualInterfacesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.service_link_virtual_interface_set
    import capo_ec2.types.string


class DescribeServiceLinkVirtualInterfacesResult(TypedDict, closed=True):
    service_link_virtual_interfaces: NotRequired[
        "capo_ec2.types.service_link_virtual_interface_set.ServiceLinkVirtualInterfaceSet"
    ]
    """<p>Describes the service link virtual interfaces.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeServiceLinkVirtualInterfacesResult:
    out: DescribeServiceLinkVirtualInterfacesResult = {}  # type: ignore[typeddict-item]
    child_service_link_virtual_interfaces = el.find("serviceLinkVirtualInterfaceSet")
    if child_service_link_virtual_interfaces is not None:
        import capo_ec2.types.service_link_virtual_interface_set

        out["service_link_virtual_interfaces"] = (
            capo_ec2.types.service_link_virtual_interface_set._deserialize_ec2_query(
                child_service_link_virtual_interfaces
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
