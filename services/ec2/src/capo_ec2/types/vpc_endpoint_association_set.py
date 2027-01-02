"""Generated from Smithy shape ``com.amazonaws.ec2#VpcEndpointAssociationSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.vpc_endpoint_association

VpcEndpointAssociationSet: TypeAlias = list[
    "capo_ec2.types.vpc_endpoint_association.VpcEndpointAssociation"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> VpcEndpointAssociationSet:
    import capo_ec2.types.vpc_endpoint_association

    out: VpcEndpointAssociationSet = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.vpc_endpoint_association._deserialize_ec2_query(child)
        )
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> VpcEndpointAssociationSet:
    import capo_ec2.types.vpc_endpoint_association

    out: VpcEndpointAssociationSet = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.vpc_endpoint_association._deserialize_ec2_query(child)
        )
    return out
