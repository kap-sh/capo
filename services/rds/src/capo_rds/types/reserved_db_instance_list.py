"""Generated from Smithy shape ``com.amazonaws.rds#ReservedDBInstanceList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.reserved_db_instance

ReservedDBInstanceList: TypeAlias = list[
    "capo_rds.types.reserved_db_instance.ReservedDBInstance"
]


# --- awsQuery ser/de ---
def deserialize_query(el: Element) -> ReservedDBInstanceList:
    import capo_rds.types.reserved_db_instance

    out: ReservedDBInstanceList = []
    for child in el.findall("ReservedDBInstance"):
        out.append(capo_rds.types.reserved_db_instance.deserialize_query(child))
    return out


def deserialize_query_flat(parent: Element, tag: str) -> ReservedDBInstanceList:
    import capo_rds.types.reserved_db_instance

    out: ReservedDBInstanceList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.reserved_db_instance.deserialize_query(child))
    return out
