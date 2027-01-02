"""Generated from Smithy shape ``com.amazonaws.ec2#PrivateDnsDetailsSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.private_dns_details

PrivateDnsDetailsSet: TypeAlias = list[
    "capo_ec2.types.private_dns_details.PrivateDnsDetails"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> PrivateDnsDetailsSet:
    import capo_ec2.types.private_dns_details

    out: PrivateDnsDetailsSet = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.private_dns_details._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> PrivateDnsDetailsSet:
    import capo_ec2.types.private_dns_details

    out: PrivateDnsDetailsSet = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.private_dns_details._deserialize_ec2_query(child))
    return out
