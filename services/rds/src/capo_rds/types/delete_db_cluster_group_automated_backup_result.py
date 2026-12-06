"""Generated from Smithy shape ``com.amazonaws.rds#DeleteDBClusterGroupAutomatedBackupResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_cluster_group_automated_backup


class DeleteDBClusterGroupAutomatedBackupResult(TypedDict, closed=True):
    db_cluster_group_automated_backup: NotRequired[
        "capo_rds.types.db_cluster_group_automated_backup.DBClusterGroupAutomatedBackup"
    ]
    """<p>The automated backup of the DB cluster group.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: DeleteDBClusterGroupAutomatedBackupResult,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "db_cluster_group_automated_backup" in value:
        import capo_rds.types.db_cluster_group_automated_backup

        capo_rds.types.db_cluster_group_automated_backup.serialize_query(
            value["db_cluster_group_automated_backup"],
            pairs,
            f"{key_prefix}DBClusterGroupAutomatedBackup",
        )


def deserialize_query(el: Element) -> DeleteDBClusterGroupAutomatedBackupResult:
    out: DeleteDBClusterGroupAutomatedBackupResult = {}  # type: ignore[typeddict-item]
    child_db_cluster_group_automated_backup = el.find("DBClusterGroupAutomatedBackup")
    if child_db_cluster_group_automated_backup is not None:
        import capo_rds.types.db_cluster_group_automated_backup

        out["db_cluster_group_automated_backup"] = (
            capo_rds.types.db_cluster_group_automated_backup.deserialize_query(
                child_db_cluster_group_automated_backup
            )
        )
    return out
