"""Generated from Smithy shape ``com.amazonaws.ec2#FlowLogSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.flow_log

FlowLogSet: TypeAlias = list["capo_ec2.types.flow_log.FlowLog"]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> FlowLogSet:
    import capo_ec2.types.flow_log

    out: FlowLogSet = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.flow_log._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> FlowLogSet:
    import capo_ec2.types.flow_log

    out: FlowLogSet = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.flow_log._deserialize_ec2_query(child))
    return out
