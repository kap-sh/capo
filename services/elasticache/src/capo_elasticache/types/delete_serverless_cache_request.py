"""Generated from Smithy shape ``com.amazonaws.elasticache#DeleteServerlessCacheRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticache.types.string


class DeleteServerlessCacheRequest(TypedDict, closed=True):
    serverless_cache_name: NotRequired["capo_elasticache.types.string.String"]
    """<p>The identifier of the serverless cache to be deleted.</p>"""
    final_snapshot_name: NotRequired["capo_elasticache.types.string.String"]
    """<p>Name of the final snapshot to be taken before the serverless cache is deleted. Available for Valkey, Redis OSS and Serverless Memcached only. Default: NULL, i.e. a final snapshot is not taken.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeleteServerlessCacheRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "serverless_cache_name" in value:
        pairs.append(
            (f"{key_prefix}ServerlessCacheName", str(value["serverless_cache_name"]))
        )
    if "final_snapshot_name" in value:
        pairs.append(
            (f"{key_prefix}FinalSnapshotName", str(value["final_snapshot_name"]))
        )
