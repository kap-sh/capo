"""Generated from Smithy shape ``com.amazonaws.rds#DocLinkList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.doc_link

DocLinkList: TypeAlias = list["capo_rds.types.doc_link.DocLink"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DocLinkList:
    import capo_rds.types.doc_link

    out: DocLinkList = []
    for child in el.findall("member"):
        out.append(capo_rds.types.doc_link._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> DocLinkList:
    import capo_rds.types.doc_link

    out: DocLinkList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.doc_link._deserialize_query(child))
    return out
