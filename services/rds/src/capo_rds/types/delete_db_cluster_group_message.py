"""Generated from Smithy shape ``com.amazonaws.rds#DeleteDBClusterGroupMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rds.types.boolean_optional
    import capo_rds.types.db_cluster_group_identifier


class DeleteDBClusterGroupMessage(TypedDict, closed=True):
    db_cluster_group_identifier: (
        "capo_rds.types.db_cluster_group_identifier.DBClusterGroupIdentifier"
    )
    """<p>The identifier of the DB cluster group to delete.</p>"""
    delete_automated_backups: NotRequired[
        "capo_rds.types.boolean_optional.BooleanOptional"
    ]
    """<p>Specifies whether to remove the automated backups of the DB cluster group immediately after you delete the DB cluster group. If you keep them, Amazon RDS retains them and you can restore from them with <code>RestoreDBClusterGroupToPointInTime</code>.</p> <p>The default is to remove the automated backups immediately after the DB cluster group is deleted.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeleteDBClusterGroupMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append(
        (
            f"{key_prefix}DBClusterGroupIdentifier",
            str(value["db_cluster_group_identifier"]),
        )
    )
    if "delete_automated_backups" in value:
        pairs.append(
            (
                f"{key_prefix}DeleteAutomatedBackups",
                "true" if value["delete_automated_backups"] else "false",
            )
        )
