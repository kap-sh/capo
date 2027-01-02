"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#StartReplicationTaskAssessmentMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.string


class StartReplicationTaskAssessmentMessage(TypedDict, closed=True):
    replication_task_arn: "capo_database_migration_service.types.string.String"
    """<p> The Amazon Resource Name (ARN) of the replication task. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StartReplicationTaskAssessmentMessage) -> dict:
    out: dict = {}
    out["ReplicationTaskArn"] = value["replication_task_arn"]
    return out
