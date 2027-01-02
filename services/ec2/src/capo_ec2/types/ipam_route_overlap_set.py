"""Generated from Smithy shape ``com.amazonaws.ec2#IpamRouteOverlapSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.ipam_route_overlap

IpamRouteOverlapSet: TypeAlias = list[
    "capo_ec2.types.ipam_route_overlap.IpamRouteOverlap"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> IpamRouteOverlapSet:
    import capo_ec2.types.ipam_route_overlap

    out: IpamRouteOverlapSet = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.ipam_route_overlap._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> IpamRouteOverlapSet:
    import capo_ec2.types.ipam_route_overlap

    out: IpamRouteOverlapSet = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.ipam_route_overlap._deserialize_ec2_query(child))
    return out
