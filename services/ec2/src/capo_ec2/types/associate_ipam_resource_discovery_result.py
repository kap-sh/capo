"""Generated from Smithy shape ``com.amazonaws.ec2#AssociateIpamResourceDiscoveryResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.ipam_resource_discovery_association


class AssociateIpamResourceDiscoveryResult(TypedDict, closed=True):
    ipam_resource_discovery_association: NotRequired[
        "capo_ec2.types.ipam_resource_discovery_association.IpamResourceDiscoveryAssociation"
    ]
    """<p>A resource discovery association. An associated resource discovery is a resource discovery that has been associated with an IPAM.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> AssociateIpamResourceDiscoveryResult:
    out: AssociateIpamResourceDiscoveryResult = {}  # type: ignore[typeddict-item]
    child_ipam_resource_discovery_association = el.find(
        "ipamResourceDiscoveryAssociation"
    )
    if child_ipam_resource_discovery_association is not None:
        import capo_ec2.types.ipam_resource_discovery_association

        out["ipam_resource_discovery_association"] = (
            capo_ec2.types.ipam_resource_discovery_association._deserialize_ec2_query(
                child_ipam_resource_discovery_association
            )
        )
    return out
