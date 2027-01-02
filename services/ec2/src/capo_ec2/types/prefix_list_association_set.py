"""Generated from Smithy shape ``com.amazonaws.ec2#PrefixListAssociationSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.prefix_list_association

PrefixListAssociationSet: TypeAlias = list[
    "capo_ec2.types.prefix_list_association.PrefixListAssociation"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> PrefixListAssociationSet:
    import capo_ec2.types.prefix_list_association

    out: PrefixListAssociationSet = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.prefix_list_association._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> PrefixListAssociationSet:
    import capo_ec2.types.prefix_list_association

    out: PrefixListAssociationSet = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.prefix_list_association._deserialize_ec2_query(child))
    return out
