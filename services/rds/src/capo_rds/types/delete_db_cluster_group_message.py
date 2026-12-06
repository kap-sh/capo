"""Generated from Smithy shape ``com.amazonaws.rds#DeleteDBClusterGroupMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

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
def serialize_query(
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


def deserialize_query(el: Element) -> DeleteDBClusterGroupMessage:
    out: DeleteDBClusterGroupMessage = {}  # type: ignore[typeddict-item]
    child_db_cluster_group_identifier = el.find("DBClusterGroupIdentifier")
    if child_db_cluster_group_identifier is not None:
        out["db_cluster_group_identifier"] = str(
            child_db_cluster_group_identifier.text or ""
        )
    else:
        out["db_cluster_group_identifier"] = ""
    child_delete_automated_backups = el.find("DeleteAutomatedBackups")
    if child_delete_automated_backups is not None:
        out["delete_automated_backups"] = (
            child_delete_automated_backups.text or ""
        ).lower() == "true"
    return out
