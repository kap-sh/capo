"""Generated from Smithy shape ``com.amazonaws.elasticache#CacheSecurityGroups``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.cache_security_group

CacheSecurityGroups: TypeAlias = list[
    "capo_elasticache.types.cache_security_group.CacheSecurityGroup"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> CacheSecurityGroups:
    import capo_elasticache.types.cache_security_group

    out: CacheSecurityGroups = []
    for child in el.findall("CacheSecurityGroup"):
        out.append(
            capo_elasticache.types.cache_security_group._deserialize_query(child)
        )
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> CacheSecurityGroups:
    import capo_elasticache.types.cache_security_group

    out: CacheSecurityGroups = []
    for child in parent.findall(tag):
        out.append(
            capo_elasticache.types.cache_security_group._deserialize_query(child)
        )
    return out
