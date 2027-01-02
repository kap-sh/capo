"""Generated from Smithy shape ``com.amazonaws.elasticache#CreateServerlessCacheSnapshotResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.serverless_cache_snapshot


class CreateServerlessCacheSnapshotResponse(TypedDict, closed=True):
    serverless_cache_snapshot: NotRequired[
        "capo_elasticache.types.serverless_cache_snapshot.ServerlessCacheSnapshot"
    ]
    """<p>The state of a serverless cache snapshot at a specific point in time, to the millisecond. Available for Valkey, Redis OSS and Serverless Memcached only.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> CreateServerlessCacheSnapshotResponse:
    out: CreateServerlessCacheSnapshotResponse = {}  # type: ignore[typeddict-item]
    child_serverless_cache_snapshot = el.find("ServerlessCacheSnapshot")
    if child_serverless_cache_snapshot is not None:
        import capo_elasticache.types.serverless_cache_snapshot

        out["serverless_cache_snapshot"] = (
            capo_elasticache.types.serverless_cache_snapshot._deserialize_query(
                child_serverless_cache_snapshot
            )
        )
    return out
