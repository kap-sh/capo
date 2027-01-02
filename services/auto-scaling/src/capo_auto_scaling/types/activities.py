"""Generated from Smithy shape ``com.amazonaws.autoscaling#Activities``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_auto_scaling._protocol.xml import Element

if TYPE_CHECKING:
    import capo_auto_scaling.types.activity

Activities: TypeAlias = list["capo_auto_scaling.types.activity.Activity"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> Activities:
    import capo_auto_scaling.types.activity

    out: Activities = []
    for child in el.findall("member"):
        out.append(capo_auto_scaling.types.activity._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> Activities:
    import capo_auto_scaling.types.activity

    out: Activities = []
    for child in parent.findall(tag):
        out.append(capo_auto_scaling.types.activity._deserialize_query(child))
    return out
