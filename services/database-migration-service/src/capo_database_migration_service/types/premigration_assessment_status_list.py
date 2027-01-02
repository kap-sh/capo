"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#PremigrationAssessmentStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_database_migration_service.types.premigration_assessment_status

PremigrationAssessmentStatusList: TypeAlias = list[
    "capo_database_migration_service.types.premigration_assessment_status.PremigrationAssessmentStatus"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PremigrationAssessmentStatusList:
    import capo_database_migration_service.types.premigration_assessment_status

    out: PremigrationAssessmentStatusList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_database_migration_service.types.premigration_assessment_status._deserialize_aws_json_1_1(
                item
            )
        )
    return out
