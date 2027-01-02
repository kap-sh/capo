"""Generated from Smithy shape ``com.amazonaws.ec2#DhcpOptionsList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.dhcp_options

DhcpOptionsList: TypeAlias = list["capo_ec2.types.dhcp_options.DhcpOptions"]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DhcpOptionsList:
    import capo_ec2.types.dhcp_options

    out: DhcpOptionsList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.dhcp_options._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> DhcpOptionsList:
    import capo_ec2.types.dhcp_options

    out: DhcpOptionsList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.dhcp_options._deserialize_ec2_query(child))
    return out
