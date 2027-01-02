"""Generated from Smithy shape ``com.amazonaws.redshift#ReservedNodeList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.reserved_node

ReservedNodeList: TypeAlias = list["capo_redshift.types.reserved_node.ReservedNode"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ReservedNodeList:
    import capo_redshift.types.reserved_node

    out: ReservedNodeList = []
    for child in el.findall("ReservedNode"):
        out.append(capo_redshift.types.reserved_node._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> ReservedNodeList:
    import capo_redshift.types.reserved_node

    out: ReservedNodeList = []
    for child in parent.findall(tag):
        out.append(capo_redshift.types.reserved_node._deserialize_query(child))
    return out
