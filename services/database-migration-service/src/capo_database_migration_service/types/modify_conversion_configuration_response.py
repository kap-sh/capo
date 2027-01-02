"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#ModifyConversionConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.string


class ModifyConversionConfigurationResponse(TypedDict, closed=True):
    migration_project_identifier: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p>The name or Amazon Resource Name (ARN) of the modified configuration.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ModifyConversionConfigurationResponse:
    out: ModifyConversionConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("MigrationProjectIdentifier") is not None:
        out["migration_project_identifier"] = data["MigrationProjectIdentifier"]
    return out
