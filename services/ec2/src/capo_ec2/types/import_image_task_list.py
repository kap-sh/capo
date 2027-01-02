"""Generated from Smithy shape ``com.amazonaws.ec2#ImportImageTaskList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.import_image_task

ImportImageTaskList: TypeAlias = list[
    "capo_ec2.types.import_image_task.ImportImageTask"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ImportImageTaskList:
    import capo_ec2.types.import_image_task

    out: ImportImageTaskList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.import_image_task._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> ImportImageTaskList:
    import capo_ec2.types.import_image_task

    out: ImportImageTaskList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.import_image_task._deserialize_ec2_query(child))
    return out


def _redact_sensitive(value: ImportImageTaskList) -> list[Any]:
    import capo_ec2.types.import_image_task

    return [capo_ec2.types.import_image_task._redact_sensitive(item) for item in value]
