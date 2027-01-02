"""Generated from Smithy shape ``com.amazonaws.docdb#CACertificateIdentifiersList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_docdb._protocol.xml import Element

if TYPE_CHECKING:
    import capo_docdb.types.string

CACertificateIdentifiersList: TypeAlias = list["capo_docdb.types.string.String"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> CACertificateIdentifiersList:
    out: CACertificateIdentifiersList = []
    for child in el.findall("member"):
        out.append(str(child.text or ""))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> CACertificateIdentifiersList:
    out: CACertificateIdentifiersList = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
