"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#DeleteMigrationProjectMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.string


class DeleteMigrationProjectMessage(TypedDict, closed=True):
    migration_project_identifier: "capo_database_migration_service.types.string.String"
    """<p>The name or Amazon Resource Name (ARN) of the migration project to delete.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteMigrationProjectMessage) -> dict:
    out: dict = {}
    out["MigrationProjectIdentifier"] = value["migration_project_identifier"]
    return out
