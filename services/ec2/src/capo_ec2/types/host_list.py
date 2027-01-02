"""Generated from Smithy shape ``com.amazonaws.ec2#HostList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.host

HostList: TypeAlias = list["capo_ec2.types.host.Host"]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> HostList:
    import capo_ec2.types.host

    out: HostList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.host._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> HostList:
    import capo_ec2.types.host

    out: HostList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.host._deserialize_ec2_query(child))
    return out
