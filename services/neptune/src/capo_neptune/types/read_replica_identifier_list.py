"""Generated from Smithy shape ``com.amazonaws.neptune#ReadReplicaIdentifierList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_neptune._protocol.xml import Element

if TYPE_CHECKING:
    import capo_neptune.types.string

ReadReplicaIdentifierList: TypeAlias = list["capo_neptune.types.string.String"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ReadReplicaIdentifierList:
    out: ReadReplicaIdentifierList = []
    for child in el.findall("ReadReplicaIdentifier"):
        out.append(str(child.text or ""))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> ReadReplicaIdentifierList:
    out: ReadReplicaIdentifierList = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
