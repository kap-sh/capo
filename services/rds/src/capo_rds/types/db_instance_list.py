"""Generated from Smithy shape ``com.amazonaws.rds#DBInstanceList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_instance

DBInstanceList: TypeAlias = list["capo_rds.types.db_instance.DBInstance"]


# --- awsQuery ser/de ---
def deserialize_query(el: Element) -> DBInstanceList:
    import capo_rds.types.db_instance

    out: DBInstanceList = []
    for child in el.findall("DBInstance"):
        out.append(capo_rds.types.db_instance.deserialize_query(child))
    return out


def deserialize_query_flat(parent: Element, tag: str) -> DBInstanceList:
    import capo_rds.types.db_instance

    out: DBInstanceList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.db_instance.deserialize_query(child))
    return out


def redact_sensitive(value: DBInstanceList) -> list[Any]:
    import capo_rds.types.db_instance

    return [capo_rds.types.db_instance.redact_sensitive(item) for item in value]
