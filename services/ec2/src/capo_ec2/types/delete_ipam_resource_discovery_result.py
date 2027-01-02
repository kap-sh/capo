"""Generated from Smithy shape ``com.amazonaws.ec2#DeleteIpamResourceDiscoveryResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.ipam_resource_discovery


class DeleteIpamResourceDiscoveryResult(TypedDict, closed=True):
    ipam_resource_discovery: NotRequired[
        "capo_ec2.types.ipam_resource_discovery.IpamResourceDiscovery"
    ]
    """<p>The IPAM resource discovery.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DeleteIpamResourceDiscoveryResult:
    out: DeleteIpamResourceDiscoveryResult = {}  # type: ignore[typeddict-item]
    child_ipam_resource_discovery = el.find("ipamResourceDiscovery")
    if child_ipam_resource_discovery is not None:
        import capo_ec2.types.ipam_resource_discovery

        out["ipam_resource_discovery"] = (
            capo_ec2.types.ipam_resource_discovery._deserialize_ec2_query(
                child_ipam_resource_discovery
            )
        )
    return out
