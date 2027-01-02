"""Generated from Smithy shape ``com.amazonaws.ec2#PrefixListSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.prefix_list

PrefixListSet: TypeAlias = list["capo_ec2.types.prefix_list.PrefixList"]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> PrefixListSet:
    import capo_ec2.types.prefix_list

    out: PrefixListSet = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.prefix_list._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> PrefixListSet:
    import capo_ec2.types.prefix_list

    out: PrefixListSet = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.prefix_list._deserialize_ec2_query(child))
    return out
