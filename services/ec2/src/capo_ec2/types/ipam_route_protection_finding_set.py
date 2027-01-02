"""Generated from Smithy shape ``com.amazonaws.ec2#IpamRouteProtectionFindingSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.ipam_route_protection_finding

IpamRouteProtectionFindingSet: TypeAlias = list[
    "capo_ec2.types.ipam_route_protection_finding.IpamRouteProtectionFinding"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> IpamRouteProtectionFindingSet:
    import capo_ec2.types.ipam_route_protection_finding

    out: IpamRouteProtectionFindingSet = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.ipam_route_protection_finding._deserialize_ec2_query(child)
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> IpamRouteProtectionFindingSet:
    import capo_ec2.types.ipam_route_protection_finding

    out: IpamRouteProtectionFindingSet = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.ipam_route_protection_finding._deserialize_ec2_query(child)
        )
    return out
