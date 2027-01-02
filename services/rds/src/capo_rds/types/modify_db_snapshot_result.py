"""Generated from Smithy shape ``com.amazonaws.rds#ModifyDBSnapshotResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_snapshot


class ModifyDBSnapshotResult(TypedDict, closed=True):
    db_snapshot: NotRequired["capo_rds.types.db_snapshot.DBSnapshot"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ModifyDBSnapshotResult:
    out: ModifyDBSnapshotResult = {}  # type: ignore[typeddict-item]
    child_db_snapshot = el.find("DBSnapshot")
    if child_db_snapshot is not None:
        import capo_rds.types.db_snapshot

        out["db_snapshot"] = capo_rds.types.db_snapshot._deserialize_query(
            child_db_snapshot
        )
    return out
