"""Generated from Smithy shape ``com.amazonaws.rds#StopDBInstanceAutomatedBackupsReplicationMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rds.types.string


class StopDBInstanceAutomatedBackupsReplicationMessage(TypedDict, closed=True):
    source_db_instance_arn: NotRequired["capo_rds.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the source DB instance for which to stop replicating automate backups, for example, <code>arn:aws:rds:us-west-2:123456789012:db:mydatabase</code>.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: StopDBInstanceAutomatedBackupsReplicationMessage,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "source_db_instance_arn" in value:
        pairs.append(
            (f"{key_prefix}SourceDBInstanceArn", str(value["source_db_instance_arn"]))
        )
