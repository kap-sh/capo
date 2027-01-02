"""Generated from Smithy shape ``com.amazonaws.neptune#DBClusterEndpointList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_neptune._protocol.xml import Element

if TYPE_CHECKING:
    import capo_neptune.types.db_cluster_endpoint

DBClusterEndpointList: TypeAlias = list[
    "capo_neptune.types.db_cluster_endpoint.DBClusterEndpoint"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DBClusterEndpointList:
    import capo_neptune.types.db_cluster_endpoint

    out: DBClusterEndpointList = []
    for child in el.findall("DBClusterEndpointList"):
        out.append(capo_neptune.types.db_cluster_endpoint._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> DBClusterEndpointList:
    import capo_neptune.types.db_cluster_endpoint

    out: DBClusterEndpointList = []
    for child in parent.findall(tag):
        out.append(capo_neptune.types.db_cluster_endpoint._deserialize_query(child))
    return out
