"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#StartReplicationTaskAssessmentRunResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.replication_task_assessment_run


class StartReplicationTaskAssessmentRunResponse(TypedDict, closed=True):
    replication_task_assessment_run: NotRequired[
        "capo_database_migration_service.types.replication_task_assessment_run.ReplicationTaskAssessmentRun"
    ]
    """<p>The premigration assessment run that was started.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StartReplicationTaskAssessmentRunResponse:
    out: StartReplicationTaskAssessmentRunResponse = {}  # type: ignore[typeddict-item]
    if data.get("ReplicationTaskAssessmentRun") is not None:
        import capo_database_migration_service.types.replication_task_assessment_run

        out["replication_task_assessment_run"] = (
            capo_database_migration_service.types.replication_task_assessment_run._deserialize_aws_json_1_1(
                data["ReplicationTaskAssessmentRun"]
            )
        )
    return out
