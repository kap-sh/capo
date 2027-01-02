"""Generated from Smithy shape ``com.amazonaws.ec2#IpamResourceDiscoverySet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.ipam_resource_discovery

IpamResourceDiscoverySet: TypeAlias = list[
    "capo_ec2.types.ipam_resource_discovery.IpamResourceDiscovery"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> IpamResourceDiscoverySet:
    import capo_ec2.types.ipam_resource_discovery

    out: IpamResourceDiscoverySet = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.ipam_resource_discovery._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> IpamResourceDiscoverySet:
    import capo_ec2.types.ipam_resource_discovery

    out: IpamResourceDiscoverySet = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.ipam_resource_discovery._deserialize_ec2_query(child))
    return out
