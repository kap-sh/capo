"""Generated from Smithy shape ``com.amazonaws.ec2#InstanceStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.instance_status

InstanceStatusList: TypeAlias = list["capo_ec2.types.instance_status.InstanceStatus"]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> InstanceStatusList:
    import capo_ec2.types.instance_status

    out: InstanceStatusList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.instance_status._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> InstanceStatusList:
    import capo_ec2.types.instance_status

    out: InstanceStatusList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.instance_status._deserialize_ec2_query(child))
    return out
