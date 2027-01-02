"""Generated from Smithy shape ``com.amazonaws.ec2#IpamPrefixListResolverSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.ipam_prefix_list_resolver

IpamPrefixListResolverSet: TypeAlias = list[
    "capo_ec2.types.ipam_prefix_list_resolver.IpamPrefixListResolver"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> IpamPrefixListResolverSet:
    import capo_ec2.types.ipam_prefix_list_resolver

    out: IpamPrefixListResolverSet = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.ipam_prefix_list_resolver._deserialize_ec2_query(child)
        )
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> IpamPrefixListResolverSet:
    import capo_ec2.types.ipam_prefix_list_resolver

    out: IpamPrefixListResolverSet = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.ipam_prefix_list_resolver._deserialize_ec2_query(child)
        )
    return out
