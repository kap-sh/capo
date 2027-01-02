"""Generated from Smithy shape ``com.amazonaws.neptune#ReadReplicaDBInstanceIdentifierList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_neptune._protocol.xml import Element

if TYPE_CHECKING:
    import capo_neptune.types.string

ReadReplicaDBInstanceIdentifierList: TypeAlias = list[
    "capo_neptune.types.string.String"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ReadReplicaDBInstanceIdentifierList:
    out: ReadReplicaDBInstanceIdentifierList = []
    for child in el.findall("ReadReplicaDBInstanceIdentifier"):
        out.append(str(child.text or ""))
    return out


def _deserialize_query_flat(
    parent: Element, tag: str
) -> ReadReplicaDBInstanceIdentifierList:
    out: ReadReplicaDBInstanceIdentifierList = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
