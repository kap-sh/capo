"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#BatchStartRecommendationsErrorEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_database_migration_service.types.batch_start_recommendations_error_entry

BatchStartRecommendationsErrorEntryList: TypeAlias = list[
    "capo_database_migration_service.types.batch_start_recommendations_error_entry.BatchStartRecommendationsErrorEntry"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> BatchStartRecommendationsErrorEntryList:
    import capo_database_migration_service.types.batch_start_recommendations_error_entry

    out: BatchStartRecommendationsErrorEntryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_database_migration_service.types.batch_start_recommendations_error_entry._deserialize_aws_json_1_1(
                item
            )
        )
    return out
