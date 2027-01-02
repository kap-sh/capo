"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#GetMigrationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_model_building_service.types.migration_summary_list
    import capo_lex_model_building_service.types.next_token


class GetMigrationsResponse(TypedDict, closed=True):
    migration_summaries: NotRequired[
        "capo_lex_model_building_service.types.migration_summary_list.MigrationSummaryList"
    ]
    """<p>An array of summaries for migrations from Amazon Lex V1 to Amazon Lex V2. To see details of the migration, use the <code>migrationId</code> from the summary in a call to the operation.</p>"""
    next_token: NotRequired[
        "capo_lex_model_building_service.types.next_token.NextToken"
    ]
    """<p>If the response is truncated, it includes a pagination token that you can specify in your next request to fetch the next page of migrations.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetMigrationsResponse:
    out: GetMigrationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("migrationSummaries") is not None:
        import capo_lex_model_building_service.types.migration_summary_list

        out["migration_summaries"] = (
            capo_lex_model_building_service.types.migration_summary_list._deserialize_json(
                data["migrationSummaries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
