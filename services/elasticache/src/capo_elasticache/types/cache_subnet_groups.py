"""Generated from Smithy shape ``com.amazonaws.elasticache#CacheSubnetGroups``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.cache_subnet_group

CacheSubnetGroups: TypeAlias = list[
    "capo_elasticache.types.cache_subnet_group.CacheSubnetGroup"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> CacheSubnetGroups:
    import capo_elasticache.types.cache_subnet_group

    out: CacheSubnetGroups = []
    for child in el.findall("CacheSubnetGroup"):
        out.append(capo_elasticache.types.cache_subnet_group._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> CacheSubnetGroups:
    import capo_elasticache.types.cache_subnet_group

    out: CacheSubnetGroups = []
    for child in parent.findall(tag):
        out.append(capo_elasticache.types.cache_subnet_group._deserialize_query(child))
    return out
