"""Generated from Smithy shape ``com.amazonaws.ec2#Ipv6PoolSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.ipv6_pool

Ipv6PoolSet: TypeAlias = list["capo_ec2.types.ipv6_pool.Ipv6Pool"]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> Ipv6PoolSet:
    import capo_ec2.types.ipv6_pool

    out: Ipv6PoolSet = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.ipv6_pool._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> Ipv6PoolSet:
    import capo_ec2.types.ipv6_pool

    out: Ipv6PoolSet = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.ipv6_pool._deserialize_ec2_query(child))
    return out
