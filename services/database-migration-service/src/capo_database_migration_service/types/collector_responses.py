"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#CollectorResponses``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_database_migration_service.types.collector_response

CollectorResponses: TypeAlias = list[
    "capo_database_migration_service.types.collector_response.CollectorResponse"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CollectorResponses:
    import capo_database_migration_service.types.collector_response

    out: CollectorResponses = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_database_migration_service.types.collector_response._deserialize_aws_json_1_1(
                item
            )
        )
    return out
