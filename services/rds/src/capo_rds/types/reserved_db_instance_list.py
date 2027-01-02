"""Generated from Smithy shape ``com.amazonaws.rds#ReservedDBInstanceList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.reserved_db_instance

ReservedDBInstanceList: TypeAlias = list[
    "capo_rds.types.reserved_db_instance.ReservedDBInstance"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ReservedDBInstanceList:
    import capo_rds.types.reserved_db_instance

    out: ReservedDBInstanceList = []
    for child in el.findall("ReservedDBInstance"):
        out.append(capo_rds.types.reserved_db_instance._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> ReservedDBInstanceList:
    import capo_rds.types.reserved_db_instance

    out: ReservedDBInstanceList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.reserved_db_instance._deserialize_query(child))
    return out
