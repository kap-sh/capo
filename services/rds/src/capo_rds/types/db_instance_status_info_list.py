"""Generated from Smithy shape ``com.amazonaws.rds#DBInstanceStatusInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_instance_status_info

DBInstanceStatusInfoList: TypeAlias = list[
    "capo_rds.types.db_instance_status_info.DBInstanceStatusInfo"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DBInstanceStatusInfoList:
    import capo_rds.types.db_instance_status_info

    out: DBInstanceStatusInfoList = []
    for child in el.findall("DBInstanceStatusInfo"):
        out.append(capo_rds.types.db_instance_status_info._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> DBInstanceStatusInfoList:
    import capo_rds.types.db_instance_status_info

    out: DBInstanceStatusInfoList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.db_instance_status_info._deserialize_query(child))
    return out
