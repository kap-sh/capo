"""Generated from Smithy shape ``com.amazonaws.elasticache#CreateSnapshotResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.snapshot


class CreateSnapshotResult(TypedDict, closed=True):
    snapshot: NotRequired["capo_elasticache.types.snapshot.Snapshot"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> CreateSnapshotResult:
    out: CreateSnapshotResult = {}  # type: ignore[typeddict-item]
    child_snapshot = el.find("Snapshot")
    if child_snapshot is not None:
        import capo_elasticache.types.snapshot

        out["snapshot"] = capo_elasticache.types.snapshot._deserialize_query(
            child_snapshot
        )
    return out
