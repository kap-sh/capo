"""Generated from Smithy shape ``com.amazonaws.ec2#InstanceMonitoringList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.instance_monitoring

InstanceMonitoringList: TypeAlias = list[
    "capo_ec2.types.instance_monitoring.InstanceMonitoring"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> InstanceMonitoringList:
    import capo_ec2.types.instance_monitoring

    out: InstanceMonitoringList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.instance_monitoring._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> InstanceMonitoringList:
    import capo_ec2.types.instance_monitoring

    out: InstanceMonitoringList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.instance_monitoring._deserialize_ec2_query(child))
    return out
