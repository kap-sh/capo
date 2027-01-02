"""Generated from Smithy shape ``com.amazonaws.rds#DBSecurityGroups``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_security_group

DBSecurityGroups: TypeAlias = list["capo_rds.types.db_security_group.DBSecurityGroup"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DBSecurityGroups:
    import capo_rds.types.db_security_group

    out: DBSecurityGroups = []
    for child in el.findall("DBSecurityGroup"):
        out.append(capo_rds.types.db_security_group._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> DBSecurityGroups:
    import capo_rds.types.db_security_group

    out: DBSecurityGroups = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.db_security_group._deserialize_query(child))
    return out
