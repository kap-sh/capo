"""Generated from Smithy shape ``com.amazonaws.ec2#InstanceIpv6PrefixList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.instance_ipv6_prefix

InstanceIpv6PrefixList: TypeAlias = list[
    "capo_ec2.types.instance_ipv6_prefix.InstanceIpv6Prefix"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> InstanceIpv6PrefixList:
    import capo_ec2.types.instance_ipv6_prefix

    out: InstanceIpv6PrefixList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.instance_ipv6_prefix._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> InstanceIpv6PrefixList:
    import capo_ec2.types.instance_ipv6_prefix

    out: InstanceIpv6PrefixList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.instance_ipv6_prefix._deserialize_ec2_query(child))
    return out
