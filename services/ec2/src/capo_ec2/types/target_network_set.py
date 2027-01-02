"""Generated from Smithy shape ``com.amazonaws.ec2#TargetNetworkSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.target_network

TargetNetworkSet: TypeAlias = list["capo_ec2.types.target_network.TargetNetwork"]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> TargetNetworkSet:
    import capo_ec2.types.target_network

    out: TargetNetworkSet = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.target_network._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> TargetNetworkSet:
    import capo_ec2.types.target_network

    out: TargetNetworkSet = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.target_network._deserialize_ec2_query(child))
    return out
