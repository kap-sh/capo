"""Generated from Smithy shape ``com.amazonaws.rds#DeleteDBClusterGroupAutomatedBackupMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_cluster_group_resource_id


class DeleteDBClusterGroupAutomatedBackupMessage(TypedDict, closed=True):
    db_cluster_group_resource_id: (
        "capo_rds.types.db_cluster_group_resource_id.DBClusterGroupResourceId"
    )
    """<p>The resource ID of the DB cluster group whose automated backups you want to delete. The resource ID identifies the backups even after the DB cluster group is deleted.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: DeleteDBClusterGroupAutomatedBackupMessage,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append(
        (
            f"{key_prefix}DBClusterGroupResourceId",
            str(value["db_cluster_group_resource_id"]),
        )
    )


def deserialize_query(el: Element) -> DeleteDBClusterGroupAutomatedBackupMessage:
    out: DeleteDBClusterGroupAutomatedBackupMessage = {}  # type: ignore[typeddict-item]
    child_db_cluster_group_resource_id = el.find("DBClusterGroupResourceId")
    if child_db_cluster_group_resource_id is not None:
        out["db_cluster_group_resource_id"] = str(
            child_db_cluster_group_resource_id.text or ""
        )
    else:
        out["db_cluster_group_resource_id"] = ""
    return out
