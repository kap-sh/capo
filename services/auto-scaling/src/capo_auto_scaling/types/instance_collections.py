"""Generated from Smithy shape ``com.amazonaws.autoscaling#InstanceCollections``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_auto_scaling._protocol.xml import Element

if TYPE_CHECKING:
    import capo_auto_scaling.types.instance_collection

InstanceCollections: TypeAlias = list[
    "capo_auto_scaling.types.instance_collection.InstanceCollection"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> InstanceCollections:
    import capo_auto_scaling.types.instance_collection

    out: InstanceCollections = []
    for child in el.findall("member"):
        out.append(
            capo_auto_scaling.types.instance_collection._deserialize_query(child)
        )
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> InstanceCollections:
    import capo_auto_scaling.types.instance_collection

    out: InstanceCollections = []
    for child in parent.findall(tag):
        out.append(
            capo_auto_scaling.types.instance_collection._deserialize_query(child)
        )
    return out
