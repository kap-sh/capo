"""Generated from Smithy shape ``com.amazonaws.rds#DBMajorEngineVersionsList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_major_engine_version

DBMajorEngineVersionsList: TypeAlias = list[
    "capo_rds.types.db_major_engine_version.DBMajorEngineVersion"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DBMajorEngineVersionsList:
    import capo_rds.types.db_major_engine_version

    out: DBMajorEngineVersionsList = []
    for child in el.findall("DBMajorEngineVersion"):
        out.append(capo_rds.types.db_major_engine_version._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> DBMajorEngineVersionsList:
    import capo_rds.types.db_major_engine_version

    out: DBMajorEngineVersionsList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.db_major_engine_version._deserialize_query(child))
    return out
