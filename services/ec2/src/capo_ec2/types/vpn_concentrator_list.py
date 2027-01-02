"""Generated from Smithy shape ``com.amazonaws.ec2#VpnConcentratorList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.vpn_concentrator

VpnConcentratorList: TypeAlias = list["capo_ec2.types.vpn_concentrator.VpnConcentrator"]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> VpnConcentratorList:
    import capo_ec2.types.vpn_concentrator

    out: VpnConcentratorList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.vpn_concentrator._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> VpnConcentratorList:
    import capo_ec2.types.vpn_concentrator

    out: VpnConcentratorList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.vpn_concentrator._deserialize_ec2_query(child))
    return out
