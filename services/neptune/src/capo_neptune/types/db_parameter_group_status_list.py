"""Generated from Smithy shape ``com.amazonaws.neptune#DBParameterGroupStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_neptune._protocol.xml import Element

if TYPE_CHECKING:
    import capo_neptune.types.db_parameter_group_status

DBParameterGroupStatusList: TypeAlias = list[
    "capo_neptune.types.db_parameter_group_status.DBParameterGroupStatus"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DBParameterGroupStatusList:
    import capo_neptune.types.db_parameter_group_status

    out: DBParameterGroupStatusList = []
    for child in el.findall("DBParameterGroup"):
        out.append(
            capo_neptune.types.db_parameter_group_status._deserialize_query(child)
        )
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> DBParameterGroupStatusList:
    import capo_neptune.types.db_parameter_group_status

    out: DBParameterGroupStatusList = []
    for child in parent.findall(tag):
        out.append(
            capo_neptune.types.db_parameter_group_status._deserialize_query(child)
        )
    return out
