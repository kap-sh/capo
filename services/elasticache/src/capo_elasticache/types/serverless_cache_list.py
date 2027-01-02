"""Generated from Smithy shape ``com.amazonaws.elasticache#ServerlessCacheList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.serverless_cache

ServerlessCacheList: TypeAlias = list[
    "capo_elasticache.types.serverless_cache.ServerlessCache"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ServerlessCacheList:
    import capo_elasticache.types.serverless_cache

    out: ServerlessCacheList = []
    for child in el.findall("member"):
        out.append(capo_elasticache.types.serverless_cache._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> ServerlessCacheList:
    import capo_elasticache.types.serverless_cache

    out: ServerlessCacheList = []
    for child in parent.findall(tag):
        out.append(capo_elasticache.types.serverless_cache._deserialize_query(child))
    return out
