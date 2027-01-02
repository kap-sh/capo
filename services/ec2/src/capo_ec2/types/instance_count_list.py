"""Generated from Smithy shape ``com.amazonaws.ec2#InstanceCountList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.instance_count

InstanceCountList: TypeAlias = list["capo_ec2.types.instance_count.InstanceCount"]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> InstanceCountList:
    import capo_ec2.types.instance_count

    out: InstanceCountList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.instance_count._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> InstanceCountList:
    import capo_ec2.types.instance_count

    out: InstanceCountList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.instance_count._deserialize_ec2_query(child))
    return out
