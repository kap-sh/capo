"""Generated from Smithy shape ``com.amazonaws.autoscaling#Instances``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_auto_scaling._protocol.xml import Element

if TYPE_CHECKING:
    import capo_auto_scaling.types.instance

Instances: TypeAlias = list["capo_auto_scaling.types.instance.Instance"]


# --- awsQuery ser/de ---
def deserialize_query(el: Element) -> Instances:
    import capo_auto_scaling.types.instance

    out: Instances = []
    for child in el.findall("member"):
        out.append(capo_auto_scaling.types.instance.deserialize_query(child))
    return out


def deserialize_query_flat(parent: Element, tag: str) -> Instances:
    import capo_auto_scaling.types.instance

    out: Instances = []
    for child in parent.findall(tag):
        out.append(capo_auto_scaling.types.instance.deserialize_query(child))
    return out
