"""Generated from Smithy shape ``com.amazonaws.ec2#WorkloadsList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.workload

WorkloadsList: TypeAlias = list["capo_ec2.types.workload.Workload"]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> WorkloadsList:
    out: WorkloadsList = []
    for child in el.findall("item"):
        out.append(str(child.text or ""))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> WorkloadsList:
    out: WorkloadsList = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
