"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#ModifyMigrationProjectResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.migration_project


class ModifyMigrationProjectResponse(TypedDict, closed=True):
    migration_project: NotRequired[
        "capo_database_migration_service.types.migration_project.MigrationProject"
    ]
    """<p>The migration project that was modified.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ModifyMigrationProjectResponse:
    out: ModifyMigrationProjectResponse = {}  # type: ignore[typeddict-item]
    if data.get("MigrationProject") is not None:
        import capo_database_migration_service.types.migration_project

        out["migration_project"] = (
            capo_database_migration_service.types.migration_project._deserialize_aws_json_1_1(
                data["MigrationProject"]
            )
        )
    return out
