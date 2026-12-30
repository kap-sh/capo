"""Generated from Smithy shape ``com.amazonaws.autoscaling#TagDescriptionList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_auto_scaling._protocol.xml import Element

if TYPE_CHECKING:
    import capo_auto_scaling.types.tag_description

TagDescriptionList: TypeAlias = list[
    "capo_auto_scaling.types.tag_description.TagDescription"
]


# --- awsQuery ser/de ---
def deserialize_query(el: Element) -> TagDescriptionList:
    import capo_auto_scaling.types.tag_description

    out: TagDescriptionList = []
    for child in el.findall("member"):
        out.append(capo_auto_scaling.types.tag_description.deserialize_query(child))
    return out


def deserialize_query_flat(parent: Element, tag: str) -> TagDescriptionList:
    import capo_auto_scaling.types.tag_description

    out: TagDescriptionList = []
    for child in parent.findall(tag):
        out.append(capo_auto_scaling.types.tag_description.deserialize_query(child))
    return out
