"""Generated from Smithy shape ``com.amazonaws.ec2#DnsEntrySet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.dns_entry

DnsEntrySet: TypeAlias = list["capo_ec2.types.dns_entry.DnsEntry"]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DnsEntrySet:
    import capo_ec2.types.dns_entry

    out: DnsEntrySet = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.dns_entry._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> DnsEntrySet:
    import capo_ec2.types.dns_entry

    out: DnsEntrySet = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.dns_entry._deserialize_ec2_query(child))
    return out
