"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#InventoryData``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.integer_optional


class InventoryData(TypedDict, closed=True):
    number_of_databases: NotRequired[
        "capo_database_migration_service.types.integer_optional.IntegerOptional"
    ]
    """<p>The number of databases in the Fleet Advisor collector inventory.</p>"""
    number_of_schemas: NotRequired[
        "capo_database_migration_service.types.integer_optional.IntegerOptional"
    ]
    """<p>The number of schemas in the Fleet Advisor collector inventory.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> InventoryData:
    out: InventoryData = {}  # type: ignore[typeddict-item]
    if data.get("NumberOfDatabases") is not None:
        out["number_of_databases"] = data["NumberOfDatabases"]
    if data.get("NumberOfSchemas") is not None:
        out["number_of_schemas"] = data["NumberOfSchemas"]
    return out
