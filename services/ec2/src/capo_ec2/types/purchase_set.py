"""Generated from Smithy shape ``com.amazonaws.ec2#PurchaseSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.purchase

PurchaseSet: TypeAlias = list["capo_ec2.types.purchase.Purchase"]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> PurchaseSet:
    import capo_ec2.types.purchase

    out: PurchaseSet = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.purchase._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> PurchaseSet:
    import capo_ec2.types.purchase

    out: PurchaseSet = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.purchase._deserialize_ec2_query(child))
    return out
