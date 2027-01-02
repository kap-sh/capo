"""Generated from Smithy shape ``com.amazonaws.ec2#ByoasnSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.byoasn

ByoasnSet: TypeAlias = list["capo_ec2.types.byoasn.Byoasn"]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ByoasnSet:
    import capo_ec2.types.byoasn

    out: ByoasnSet = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.byoasn._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> ByoasnSet:
    import capo_ec2.types.byoasn

    out: ByoasnSet = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.byoasn._deserialize_ec2_query(child))
    return out
