"""Generated from Smithy shape ``com.amazonaws.ec2#SecondarySubnetList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.secondary_subnet

SecondarySubnetList: TypeAlias = list["capo_ec2.types.secondary_subnet.SecondarySubnet"]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> SecondarySubnetList:
    import capo_ec2.types.secondary_subnet

    out: SecondarySubnetList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.secondary_subnet._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> SecondarySubnetList:
    import capo_ec2.types.secondary_subnet

    out: SecondarySubnetList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.secondary_subnet._deserialize_ec2_query(child))
    return out
