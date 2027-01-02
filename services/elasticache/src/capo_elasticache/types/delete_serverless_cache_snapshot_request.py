"""Generated from Smithy shape ``com.amazonaws.elasticache#DeleteServerlessCacheSnapshotRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticache.types.string


class DeleteServerlessCacheSnapshotRequest(TypedDict, closed=True):
    serverless_cache_snapshot_name: NotRequired["capo_elasticache.types.string.String"]
    """<p>Idenfitier of the snapshot to be deleted. Available for Valkey, Redis OSS and Serverless Memcached only.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeleteServerlessCacheSnapshotRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "serverless_cache_snapshot_name" in value:
        pairs.append(
            (
                f"{key_prefix}ServerlessCacheSnapshotName",
                str(value["serverless_cache_snapshot_name"]),
            )
        )
