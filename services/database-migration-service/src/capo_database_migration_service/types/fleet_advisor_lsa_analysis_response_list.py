"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#FleetAdvisorLsaAnalysisResponseList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_database_migration_service.types.fleet_advisor_lsa_analysis_response

FleetAdvisorLsaAnalysisResponseList: TypeAlias = list[
    "capo_database_migration_service.types.fleet_advisor_lsa_analysis_response.FleetAdvisorLsaAnalysisResponse"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> FleetAdvisorLsaAnalysisResponseList:
    import capo_database_migration_service.types.fleet_advisor_lsa_analysis_response

    out: FleetAdvisorLsaAnalysisResponseList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_database_migration_service.types.fleet_advisor_lsa_analysis_response._deserialize_aws_json_1_1(
                item
            )
        )
    return out
