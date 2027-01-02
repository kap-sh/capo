"""Generated from Smithy shape ``com.amazonaws.neptune#DBInstanceList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_neptune._protocol.xml import Element

if TYPE_CHECKING:
    import capo_neptune.types.db_instance

DBInstanceList: TypeAlias = list["capo_neptune.types.db_instance.DBInstance"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DBInstanceList:
    import capo_neptune.types.db_instance

    out: DBInstanceList = []
    for child in el.findall("DBInstance"):
        out.append(capo_neptune.types.db_instance._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> DBInstanceList:
    import capo_neptune.types.db_instance

    out: DBInstanceList = []
    for child in parent.findall(tag):
        out.append(capo_neptune.types.db_instance._deserialize_query(child))
    return out
