"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#StartReplicationTaskAssessmentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.replication_task


class StartReplicationTaskAssessmentResponse(TypedDict, closed=True):
    replication_task: NotRequired[
        "capo_database_migration_service.types.replication_task.ReplicationTask"
    ]
    """<p> The assessed replication task. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StartReplicationTaskAssessmentResponse:
    out: StartReplicationTaskAssessmentResponse = {}  # type: ignore[typeddict-item]
    if data.get("ReplicationTask") is not None:
        import capo_database_migration_service.types.replication_task

        out["replication_task"] = (
            capo_database_migration_service.types.replication_task._deserialize_aws_json_1_1(
                data["ReplicationTask"]
            )
        )
    return out
