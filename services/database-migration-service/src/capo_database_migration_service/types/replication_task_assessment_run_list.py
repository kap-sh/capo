"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#ReplicationTaskAssessmentRunList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_database_migration_service.types.replication_task_assessment_run

ReplicationTaskAssessmentRunList: TypeAlias = list[
    "capo_database_migration_service.types.replication_task_assessment_run.ReplicationTaskAssessmentRun"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ReplicationTaskAssessmentRunList:
    import capo_database_migration_service.types.replication_task_assessment_run

    out: ReplicationTaskAssessmentRunList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_database_migration_service.types.replication_task_assessment_run._deserialize_aws_json_1_1(
                item
            )
        )
    return out
