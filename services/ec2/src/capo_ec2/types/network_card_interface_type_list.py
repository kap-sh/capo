"""Generated from Smithy shape ``com.amazonaws.ec2#NetworkCardInterfaceTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.network_card_interface_type

NetworkCardInterfaceTypeList: TypeAlias = list[
    "capo_ec2.types.network_card_interface_type.NetworkCardInterfaceType"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> NetworkCardInterfaceTypeList:
    import capo_ec2.types.network_card_interface_type

    out: NetworkCardInterfaceTypeList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.network_card_interface_type._deserialize_ec2_query(child)
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> NetworkCardInterfaceTypeList:
    import capo_ec2.types.network_card_interface_type

    out: NetworkCardInterfaceTypeList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.network_card_interface_type._deserialize_ec2_query(child)
        )
    return out
