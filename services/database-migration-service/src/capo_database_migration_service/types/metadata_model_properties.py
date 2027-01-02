"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#MetadataModelProperties``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_database_migration_service.errors import (
    SerializationError,
)
from capo_database_migration_service.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_database_migration_service.types.statement_properties


class MetadataModelPropertiesStatementPropertiesMember(TypedDict, closed=True):
    StatementProperties: (
        "capo_database_migration_service.types.statement_properties.StatementProperties"
    )


MetadataModelProperties: TypeAlias = (
    MetadataModelPropertiesStatementPropertiesMember | UnknownUnionMember
)


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MetadataModelProperties) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"MetadataModelProperties: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "StatementProperties" in value:
        import capo_database_migration_service.types.statement_properties

        return {
            "StatementProperties": capo_database_migration_service.types.statement_properties._serialize_aws_json_1_1(
                value["StatementProperties"]
            )
        }
    else:
        raise SerializationError("MetadataModelProperties: no variant present")
