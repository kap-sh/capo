"""Generated from Smithy shape ``com.amazonaws.ec2#InstanceConnectEndpointSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.ec2_instance_connect_endpoint

InstanceConnectEndpointSet: TypeAlias = list[
    "capo_ec2.types.ec2_instance_connect_endpoint.Ec2InstanceConnectEndpoint"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> InstanceConnectEndpointSet:
    import capo_ec2.types.ec2_instance_connect_endpoint

    out: InstanceConnectEndpointSet = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.ec2_instance_connect_endpoint._deserialize_ec2_query(child)
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> InstanceConnectEndpointSet:
    import capo_ec2.types.ec2_instance_connect_endpoint

    out: InstanceConnectEndpointSet = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.ec2_instance_connect_endpoint._deserialize_ec2_query(child)
        )
    return out
