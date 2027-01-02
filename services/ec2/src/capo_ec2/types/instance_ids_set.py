"""Generated from Smithy shape ``com.amazonaws.ec2#InstanceIdsSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.instance_id

InstanceIdsSet: TypeAlias = list["capo_ec2.types.instance_id.InstanceId"]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> InstanceIdsSet:
    out: InstanceIdsSet = []
    for child in el.findall("item"):
        out.append(str(child.text or ""))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> InstanceIdsSet:
    out: InstanceIdsSet = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
