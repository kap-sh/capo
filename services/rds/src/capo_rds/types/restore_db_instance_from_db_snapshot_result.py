"""Generated from Smithy shape ``com.amazonaws.rds#RestoreDBInstanceFromDBSnapshotResult``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_instance


class RestoreDBInstanceFromDBSnapshotResult(TypedDict, closed=True):
    db_instance: NotRequired["capo_rds.types.db_instance.DBInstance"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> RestoreDBInstanceFromDBSnapshotResult:
    out: RestoreDBInstanceFromDBSnapshotResult = {}  # type: ignore[typeddict-item]
    child_db_instance = el.find("DBInstance")
    if child_db_instance is not None:
        import capo_rds.types.db_instance

        out["db_instance"] = capo_rds.types.db_instance._deserialize_query(
            child_db_instance
        )
    return out


def _redact_sensitive(value: RestoreDBInstanceFromDBSnapshotResult) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "db_instance" in value:
        import capo_rds.types.db_instance

        out["db_instance"] = capo_rds.types.db_instance._redact_sensitive(
            value["db_instance"]
        )
    return out
