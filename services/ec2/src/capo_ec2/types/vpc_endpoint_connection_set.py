"""Generated from Smithy shape ``com.amazonaws.ec2#VpcEndpointConnectionSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.vpc_endpoint_connection

VpcEndpointConnectionSet: TypeAlias = list[
    "capo_ec2.types.vpc_endpoint_connection.VpcEndpointConnection"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> VpcEndpointConnectionSet:
    import capo_ec2.types.vpc_endpoint_connection

    out: VpcEndpointConnectionSet = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.vpc_endpoint_connection._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> VpcEndpointConnectionSet:
    import capo_ec2.types.vpc_endpoint_connection

    out: VpcEndpointConnectionSet = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.vpc_endpoint_connection._deserialize_ec2_query(child))
    return out
