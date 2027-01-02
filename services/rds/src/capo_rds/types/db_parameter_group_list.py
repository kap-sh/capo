"""Generated from Smithy shape ``com.amazonaws.rds#DBParameterGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_parameter_group

DBParameterGroupList: TypeAlias = list[
    "capo_rds.types.db_parameter_group.DBParameterGroup"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DBParameterGroupList:
    import capo_rds.types.db_parameter_group

    out: DBParameterGroupList = []
    for child in el.findall("DBParameterGroup"):
        out.append(capo_rds.types.db_parameter_group._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> DBParameterGroupList:
    import capo_rds.types.db_parameter_group

    out: DBParameterGroupList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.db_parameter_group._deserialize_query(child))
    return out
