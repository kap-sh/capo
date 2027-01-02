"""Generated from Smithy shape ``com.amazonaws.ec2#AddressTransferList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.address_transfer

AddressTransferList: TypeAlias = list["capo_ec2.types.address_transfer.AddressTransfer"]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> AddressTransferList:
    import capo_ec2.types.address_transfer

    out: AddressTransferList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.address_transfer._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> AddressTransferList:
    import capo_ec2.types.address_transfer

    out: AddressTransferList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.address_transfer._deserialize_ec2_query(child))
    return out
