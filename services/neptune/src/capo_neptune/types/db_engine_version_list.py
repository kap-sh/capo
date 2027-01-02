"""Generated from Smithy shape ``com.amazonaws.neptune#DBEngineVersionList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_neptune._protocol.xml import Element

if TYPE_CHECKING:
    import capo_neptune.types.db_engine_version

DBEngineVersionList: TypeAlias = list[
    "capo_neptune.types.db_engine_version.DBEngineVersion"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DBEngineVersionList:
    import capo_neptune.types.db_engine_version

    out: DBEngineVersionList = []
    for child in el.findall("DBEngineVersion"):
        out.append(capo_neptune.types.db_engine_version._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> DBEngineVersionList:
    import capo_neptune.types.db_engine_version

    out: DBEngineVersionList = []
    for child in parent.findall(tag):
        out.append(capo_neptune.types.db_engine_version._deserialize_query(child))
    return out
