"""Generated from Smithy shape ``com.amazonaws.redshift#ImportTablesCompleted``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.string

ImportTablesCompleted: TypeAlias = list["capo_redshift.types.string.String"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ImportTablesCompleted:
    out: ImportTablesCompleted = []
    for child in el.findall("member"):
        out.append(str(child.text or ""))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> ImportTablesCompleted:
    out: ImportTablesCompleted = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
