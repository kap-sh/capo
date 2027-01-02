"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#BatchStartRecommendationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.batch_start_recommendations_error_entry_list


class BatchStartRecommendationsResponse(TypedDict, closed=True):
    error_entries: NotRequired[
        "capo_database_migration_service.types.batch_start_recommendations_error_entry_list.BatchStartRecommendationsErrorEntryList"
    ]
    """<p>A list with error details about the analysis of each source database.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BatchStartRecommendationsResponse:
    out: BatchStartRecommendationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ErrorEntries") is not None:
        import capo_database_migration_service.types.batch_start_recommendations_error_entry_list

        out["error_entries"] = (
            capo_database_migration_service.types.batch_start_recommendations_error_entry_list._deserialize_aws_json_1_1(
                data["ErrorEntries"]
            )
        )
    return out
