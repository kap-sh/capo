"""Generated from Smithy shape ``com.amazonaws.elasticache#CacheSubnetGroupMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.cache_subnet_groups
    import capo_elasticache.types.string


class CacheSubnetGroupMessage(TypedDict, closed=True):
    marker: NotRequired["capo_elasticache.types.string.String"]
    """<p>Provides an identifier to allow retrieval of paginated results.</p>"""
    cache_subnet_groups: NotRequired[
        "capo_elasticache.types.cache_subnet_groups.CacheSubnetGroups"
    ]
    """<p>A list of cache subnet groups. Each element in the list contains detailed information about one group.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> CacheSubnetGroupMessage:
    out: CacheSubnetGroupMessage = {}  # type: ignore[typeddict-item]
    child_marker = el.find("Marker")
    if child_marker is not None:
        out["marker"] = str(child_marker.text or "")
    child_cache_subnet_groups = el.find("CacheSubnetGroups")
    if child_cache_subnet_groups is not None:
        import capo_elasticache.types.cache_subnet_groups

        out["cache_subnet_groups"] = (
            capo_elasticache.types.cache_subnet_groups._deserialize_query(
                child_cache_subnet_groups
            )
        )
    return out
