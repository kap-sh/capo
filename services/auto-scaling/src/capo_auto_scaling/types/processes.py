"""Generated from Smithy shape ``com.amazonaws.autoscaling#Processes``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_auto_scaling._protocol.xml import Element

if TYPE_CHECKING:
    import capo_auto_scaling.types.process_type

Processes: TypeAlias = list["capo_auto_scaling.types.process_type.ProcessType"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> Processes:
    import capo_auto_scaling.types.process_type

    out: Processes = []
    for child in el.findall("member"):
        out.append(capo_auto_scaling.types.process_type._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> Processes:
    import capo_auto_scaling.types.process_type

    out: Processes = []
    for child in parent.findall(tag):
        out.append(capo_auto_scaling.types.process_type._deserialize_query(child))
    return out
