"""Generated from Smithy shape ``com.amazonaws.ec2#MacModificationTaskList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.mac_modification_task

MacModificationTaskList: TypeAlias = list[
    "capo_ec2.types.mac_modification_task.MacModificationTask"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> MacModificationTaskList:
    import capo_ec2.types.mac_modification_task

    out: MacModificationTaskList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.mac_modification_task._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> MacModificationTaskList:
    import capo_ec2.types.mac_modification_task

    out: MacModificationTaskList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.mac_modification_task._deserialize_ec2_query(child))
    return out
