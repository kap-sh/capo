"""Generated from Smithy shape ``com.amazonaws.elasticache#ServerlessCacheSnapshotList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.serverless_cache_snapshot

ServerlessCacheSnapshotList: TypeAlias = list[
    "capo_elasticache.types.serverless_cache_snapshot.ServerlessCacheSnapshot"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ServerlessCacheSnapshotList:
    import capo_elasticache.types.serverless_cache_snapshot

    out: ServerlessCacheSnapshotList = []
    for child in el.findall("ServerlessCacheSnapshot"):
        out.append(
            capo_elasticache.types.serverless_cache_snapshot._deserialize_query(child)
        )
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> ServerlessCacheSnapshotList:
    import capo_elasticache.types.serverless_cache_snapshot

    out: ServerlessCacheSnapshotList = []
    for child in parent.findall(tag):
        out.append(
            capo_elasticache.types.serverless_cache_snapshot._deserialize_query(child)
        )
    return out
