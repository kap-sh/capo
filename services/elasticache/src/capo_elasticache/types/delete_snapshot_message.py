"""Generated from Smithy shape ``com.amazonaws.elasticache#DeleteSnapshotMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticache.types.string


class DeleteSnapshotMessage(TypedDict, closed=True):
    snapshot_name: NotRequired["capo_elasticache.types.string.String"]
    """<p>The name of the snapshot to be deleted.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeleteSnapshotMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "snapshot_name" in value:
        pairs.append((f"{key_prefix}SnapshotName", str(value["snapshot_name"])))
