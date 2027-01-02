"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#DescribeFleetAdvisorCollectorsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.collector_responses
    import capo_database_migration_service.types.string


class DescribeFleetAdvisorCollectorsResponse(TypedDict, closed=True):
    collectors: NotRequired[
        "capo_database_migration_service.types.collector_responses.CollectorResponses"
    ]
    """<p>Provides descriptions of the Fleet Advisor collectors, including the collectors' name and ID, and the latest inventory data. </p>"""
    next_token: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>If <code>NextToken</code> is returned, there are more results available. The value of <code>NextToken</code> is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeFleetAdvisorCollectorsResponse:
    out: DescribeFleetAdvisorCollectorsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Collectors") is not None:
        import capo_database_migration_service.types.collector_responses

        out["collectors"] = (
            capo_database_migration_service.types.collector_responses._deserialize_aws_json_1_1(
                data["Collectors"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
