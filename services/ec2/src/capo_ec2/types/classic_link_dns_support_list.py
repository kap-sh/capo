"""Generated from Smithy shape ``com.amazonaws.ec2#ClassicLinkDnsSupportList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.classic_link_dns_support

ClassicLinkDnsSupportList: TypeAlias = list[
    "capo_ec2.types.classic_link_dns_support.ClassicLinkDnsSupport"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ClassicLinkDnsSupportList:
    import capo_ec2.types.classic_link_dns_support

    out: ClassicLinkDnsSupportList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.classic_link_dns_support._deserialize_ec2_query(child)
        )
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> ClassicLinkDnsSupportList:
    import capo_ec2.types.classic_link_dns_support

    out: ClassicLinkDnsSupportList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.classic_link_dns_support._deserialize_ec2_query(child)
        )
    return out
