"""Generated from Smithy shape ``com.amazonaws.ec2#ProtocolIntList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.protocol_int

ProtocolIntList: TypeAlias = list["capo_ec2.types.protocol_int.ProtocolInt"]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ProtocolIntList:
    out: ProtocolIntList = []
    for child in el.findall("item"):
        out.append(int(child.text or ""))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> ProtocolIntList:
    out: ProtocolIntList = []
    for child in parent.findall(tag):
        out.append(int(child.text or ""))
    return out
