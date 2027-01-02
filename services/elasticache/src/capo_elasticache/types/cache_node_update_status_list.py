"""Generated from Smithy shape ``com.amazonaws.elasticache#CacheNodeUpdateStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.cache_node_update_status

CacheNodeUpdateStatusList: TypeAlias = list[
    "capo_elasticache.types.cache_node_update_status.CacheNodeUpdateStatus"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> CacheNodeUpdateStatusList:
    import capo_elasticache.types.cache_node_update_status

    out: CacheNodeUpdateStatusList = []
    for child in el.findall("CacheNodeUpdateStatus"):
        out.append(
            capo_elasticache.types.cache_node_update_status._deserialize_query(child)
        )
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> CacheNodeUpdateStatusList:
    import capo_elasticache.types.cache_node_update_status

    out: CacheNodeUpdateStatusList = []
    for child in parent.findall(tag):
        out.append(
            capo_elasticache.types.cache_node_update_status._deserialize_query(child)
        )
    return out
