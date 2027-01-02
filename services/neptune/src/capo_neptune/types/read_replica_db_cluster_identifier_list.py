"""Generated from Smithy shape ``com.amazonaws.neptune#ReadReplicaDBClusterIdentifierList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_neptune._protocol.xml import Element

if TYPE_CHECKING:
    import capo_neptune.types.string

ReadReplicaDBClusterIdentifierList: TypeAlias = list["capo_neptune.types.string.String"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ReadReplicaDBClusterIdentifierList:
    out: ReadReplicaDBClusterIdentifierList = []
    for child in el.findall("ReadReplicaDBClusterIdentifier"):
        out.append(str(child.text or ""))
    return out


def _deserialize_query_flat(
    parent: Element, tag: str
) -> ReadReplicaDBClusterIdentifierList:
    out: ReadReplicaDBClusterIdentifierList = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
