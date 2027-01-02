"""Generated from Smithy shape ``com.amazonaws.rds#DeleteDBInstanceAutomatedBackupMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rds.types.string


class DeleteDBInstanceAutomatedBackupMessage(TypedDict, closed=True):
    dbi_resource_id: NotRequired["capo_rds.types.string.String"]
    """<p>The identifier for the source DB instance, which can't be changed and which is unique to an Amazon Web Services Region.</p>"""
    db_instance_automated_backups_arn: NotRequired["capo_rds.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the automated backups to delete, for example, <code>arn:aws:rds:us-east-1:123456789012:auto-backup:ab-L2IJCEXJP7XQ7HOJ4SIEXAMPLE</code>.</p> <p>This setting doesn't apply to RDS Custom.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeleteDBInstanceAutomatedBackupMessage,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dbi_resource_id" in value:
        pairs.append((f"{key_prefix}DbiResourceId", str(value["dbi_resource_id"])))
    if "db_instance_automated_backups_arn" in value:
        pairs.append(
            (
                f"{key_prefix}DBInstanceAutomatedBackupsArn",
                str(value["db_instance_automated_backups_arn"]),
            )
        )
