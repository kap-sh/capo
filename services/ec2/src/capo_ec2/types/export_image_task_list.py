"""Generated from Smithy shape ``com.amazonaws.ec2#ExportImageTaskList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.export_image_task

ExportImageTaskList: TypeAlias = list[
    "capo_ec2.types.export_image_task.ExportImageTask"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ExportImageTaskList:
    import capo_ec2.types.export_image_task

    out: ExportImageTaskList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.export_image_task._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> ExportImageTaskList:
    import capo_ec2.types.export_image_task

    out: ExportImageTaskList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.export_image_task._deserialize_ec2_query(child))
    return out
