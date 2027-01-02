"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#MetadataModelReferenceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_database_migration_service.types.metadata_model_reference

MetadataModelReferenceList: TypeAlias = list[
    "capo_database_migration_service.types.metadata_model_reference.MetadataModelReference"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> MetadataModelReferenceList:
    import capo_database_migration_service.types.metadata_model_reference

    out: MetadataModelReferenceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_database_migration_service.types.metadata_model_reference._deserialize_aws_json_1_1(
                item
            )
        )
    return out
