"""Generated from Smithy shape ``com.amazonaws.ec2#SecondaryInterfaceList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.secondary_interface

SecondaryInterfaceList: TypeAlias = list[
    "capo_ec2.types.secondary_interface.SecondaryInterface"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> SecondaryInterfaceList:
    import capo_ec2.types.secondary_interface

    out: SecondaryInterfaceList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.secondary_interface._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> SecondaryInterfaceList:
    import capo_ec2.types.secondary_interface

    out: SecondaryInterfaceList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.secondary_interface._deserialize_ec2_query(child))
    return out
