"""Generated from Smithy shape ``com.amazonaws.elasticache#ReservedCacheNodesOfferingList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.reserved_cache_nodes_offering

ReservedCacheNodesOfferingList: TypeAlias = list[
    "capo_elasticache.types.reserved_cache_nodes_offering.ReservedCacheNodesOffering"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ReservedCacheNodesOfferingList:
    import capo_elasticache.types.reserved_cache_nodes_offering

    out: ReservedCacheNodesOfferingList = []
    for child in el.findall("ReservedCacheNodesOffering"):
        out.append(
            capo_elasticache.types.reserved_cache_nodes_offering._deserialize_query(
                child
            )
        )
    return out


def _deserialize_query_flat(
    parent: Element, tag: str
) -> ReservedCacheNodesOfferingList:
    import capo_elasticache.types.reserved_cache_nodes_offering

    out: ReservedCacheNodesOfferingList = []
    for child in parent.findall(tag):
        out.append(
            capo_elasticache.types.reserved_cache_nodes_offering._deserialize_query(
                child
            )
        )
    return out
