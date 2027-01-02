"""Generated from Smithy shape ``com.amazonaws.ec2#NetworkNodeSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string

NetworkNodeSet: TypeAlias = list["capo_ec2.types.string.String"]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> NetworkNodeSet:
    out: NetworkNodeSet = []
    for child in el.findall("item"):
        out.append(str(child.text or ""))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> NetworkNodeSet:
    out: NetworkNodeSet = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
