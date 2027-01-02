"""Generated from Smithy shape ``com.amazonaws.ec2#BundleTaskList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.bundle_task

BundleTaskList: TypeAlias = list["capo_ec2.types.bundle_task.BundleTask"]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> BundleTaskList:
    import capo_ec2.types.bundle_task

    out: BundleTaskList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.bundle_task._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> BundleTaskList:
    import capo_ec2.types.bundle_task

    out: BundleTaskList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.bundle_task._deserialize_ec2_query(child))
    return out


def _redact_sensitive(value: BundleTaskList) -> list[Any]:
    import capo_ec2.types.bundle_task

    return [capo_ec2.types.bundle_task._redact_sensitive(item) for item in value]
