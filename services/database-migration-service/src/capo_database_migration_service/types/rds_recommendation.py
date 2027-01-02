"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#RdsRecommendation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.rds_configuration
    import capo_database_migration_service.types.rds_requirements


class RdsRecommendation(TypedDict, closed=True):
    requirements_to_target: NotRequired[
        "capo_database_migration_service.types.rds_requirements.RdsRequirements"
    ]
    """<p>Supplemental information about the requirements to the recommended target database on Amazon RDS.</p>"""
    target_configuration: NotRequired[
        "capo_database_migration_service.types.rds_configuration.RdsConfiguration"
    ]
    """<p>Supplemental information about the configuration of the recommended target database on Amazon RDS.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RdsRecommendation:
    out: RdsRecommendation = {}  # type: ignore[typeddict-item]
    if data.get("RequirementsToTarget") is not None:
        import capo_database_migration_service.types.rds_requirements

        out["requirements_to_target"] = (
            capo_database_migration_service.types.rds_requirements._deserialize_aws_json_1_1(
                data["RequirementsToTarget"]
            )
        )
    if data.get("TargetConfiguration") is not None:
        import capo_database_migration_service.types.rds_configuration

        out["target_configuration"] = (
            capo_database_migration_service.types.rds_configuration._deserialize_aws_json_1_1(
                data["TargetConfiguration"]
            )
        )
    return out
