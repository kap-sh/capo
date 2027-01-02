"""Generated from Smithy shape ``com.amazonaws.elasticache#PurchaseReservedCacheNodesOfferingResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.reserved_cache_node


class PurchaseReservedCacheNodesOfferingResult(TypedDict, closed=True):
    reserved_cache_node: NotRequired[
        "capo_elasticache.types.reserved_cache_node.ReservedCacheNode"
    ]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> PurchaseReservedCacheNodesOfferingResult:
    out: PurchaseReservedCacheNodesOfferingResult = {}  # type: ignore[typeddict-item]
    child_reserved_cache_node = el.find("ReservedCacheNode")
    if child_reserved_cache_node is not None:
        import capo_elasticache.types.reserved_cache_node

        out["reserved_cache_node"] = (
            capo_elasticache.types.reserved_cache_node._deserialize_query(
                child_reserved_cache_node
            )
        )
    return out
