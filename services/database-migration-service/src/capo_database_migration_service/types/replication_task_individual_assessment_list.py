"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#ReplicationTaskIndividualAssessmentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_database_migration_service.types.replication_task_individual_assessment

ReplicationTaskIndividualAssessmentList: TypeAlias = list[
    "capo_database_migration_service.types.replication_task_individual_assessment.ReplicationTaskIndividualAssessment"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ReplicationTaskIndividualAssessmentList:
    import capo_database_migration_service.types.replication_task_individual_assessment

    out: ReplicationTaskIndividualAssessmentList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_database_migration_service.types.replication_task_individual_assessment._deserialize_aws_json_1_1(
                item
            )
        )
    return out
