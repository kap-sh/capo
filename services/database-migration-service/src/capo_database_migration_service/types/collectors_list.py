"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#CollectorsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_database_migration_service.types.collector_short_info_response

CollectorsList: TypeAlias = list[
    "capo_database_migration_service.types.collector_short_info_response.CollectorShortInfoResponse"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CollectorsList:
    import capo_database_migration_service.types.collector_short_info_response

    out: CollectorsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_database_migration_service.types.collector_short_info_response._deserialize_aws_json_1_1(
                item
            )
        )
    return out
