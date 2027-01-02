"""Generated from Smithy shape ``com.amazonaws.ec2#Ipv4PrefixesList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.ipv4_prefix_specification

Ipv4PrefixesList: TypeAlias = list[
    "capo_ec2.types.ipv4_prefix_specification.Ipv4PrefixSpecification"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> Ipv4PrefixesList:
    import capo_ec2.types.ipv4_prefix_specification

    out: Ipv4PrefixesList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.ipv4_prefix_specification._deserialize_ec2_query(child)
        )
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> Ipv4PrefixesList:
    import capo_ec2.types.ipv4_prefix_specification

    out: Ipv4PrefixesList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.ipv4_prefix_specification._deserialize_ec2_query(child)
        )
    return out
