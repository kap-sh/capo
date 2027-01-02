"""Generated from Smithy shape ``com.amazonaws.redshift#TaggedResourceList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.tagged_resource

TaggedResourceList: TypeAlias = list[
    "capo_redshift.types.tagged_resource.TaggedResource"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> TaggedResourceList:
    import capo_redshift.types.tagged_resource

    out: TaggedResourceList = []
    for child in el.findall("TaggedResource"):
        out.append(capo_redshift.types.tagged_resource._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> TaggedResourceList:
    import capo_redshift.types.tagged_resource

    out: TaggedResourceList = []
    for child in parent.findall(tag):
        out.append(capo_redshift.types.tagged_resource._deserialize_query(child))
    return out
