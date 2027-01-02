"""Generated from Smithy shape ``com.amazonaws.ec2#PrefixListEntrySet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.prefix_list_entry

PrefixListEntrySet: TypeAlias = list["capo_ec2.types.prefix_list_entry.PrefixListEntry"]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> PrefixListEntrySet:
    import capo_ec2.types.prefix_list_entry

    out: PrefixListEntrySet = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.prefix_list_entry._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> PrefixListEntrySet:
    import capo_ec2.types.prefix_list_entry

    out: PrefixListEntrySet = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.prefix_list_entry._deserialize_ec2_query(child))
    return out
