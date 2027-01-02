"""Generated from Smithy shape ``com.amazonaws.rds#DBProxyEndpointList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_proxy_endpoint

DBProxyEndpointList: TypeAlias = list[
    "capo_rds.types.db_proxy_endpoint.DBProxyEndpoint"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DBProxyEndpointList:
    import capo_rds.types.db_proxy_endpoint

    out: DBProxyEndpointList = []
    for child in el.findall("member"):
        out.append(capo_rds.types.db_proxy_endpoint._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> DBProxyEndpointList:
    import capo_rds.types.db_proxy_endpoint

    out: DBProxyEndpointList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.db_proxy_endpoint._deserialize_query(child))
    return out
