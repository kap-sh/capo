"""Generated from Smithy shape ``com.amazonaws.ec2#Ipv4PrefixListResponse``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.ipv4_prefix_specification_response

Ipv4PrefixListResponse: TypeAlias = list[
    "capo_ec2.types.ipv4_prefix_specification_response.Ipv4PrefixSpecificationResponse"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> Ipv4PrefixListResponse:
    import capo_ec2.types.ipv4_prefix_specification_response

    out: Ipv4PrefixListResponse = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.ipv4_prefix_specification_response._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> Ipv4PrefixListResponse:
    import capo_ec2.types.ipv4_prefix_specification_response

    out: Ipv4PrefixListResponse = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.ipv4_prefix_specification_response._deserialize_ec2_query(
                child
            )
        )
    return out
