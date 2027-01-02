"""Generated from Smithy shape ``com.amazonaws.elasticache#CacheEngineVersionList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.cache_engine_version

CacheEngineVersionList: TypeAlias = list[
    "capo_elasticache.types.cache_engine_version.CacheEngineVersion"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> CacheEngineVersionList:
    import capo_elasticache.types.cache_engine_version

    out: CacheEngineVersionList = []
    for child in el.findall("CacheEngineVersion"):
        out.append(
            capo_elasticache.types.cache_engine_version._deserialize_query(child)
        )
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> CacheEngineVersionList:
    import capo_elasticache.types.cache_engine_version

    out: CacheEngineVersionList = []
    for child in parent.findall(tag):
        out.append(
            capo_elasticache.types.cache_engine_version._deserialize_query(child)
        )
    return out
