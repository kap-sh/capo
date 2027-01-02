"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#AssessmentReportTypesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_database_migration_service.types.assessment_report_type

AssessmentReportTypesList: TypeAlias = list[
    "capo_database_migration_service.types.assessment_report_type.AssessmentReportType"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AssessmentReportTypesList) -> list:
    import capo_database_migration_service.types.assessment_report_type

    out: list = []
    for item in value:
        out.append(
            capo_database_migration_service.types.assessment_report_type._serialize_aws_json_1_1(
                item
            )
        )
    return out
