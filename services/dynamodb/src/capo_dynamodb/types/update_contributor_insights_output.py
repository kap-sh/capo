"""Generated from Smithy shape ``com.amazonaws.dynamodb#UpdateContributorInsightsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.contributor_insights_mode
    import capo_dynamodb.types.contributor_insights_status
    import capo_dynamodb.types.index_name
    import capo_dynamodb.types.table_name


class UpdateContributorInsightsOutput(TypedDict, closed=True):
    table_name: NotRequired["capo_dynamodb.types.table_name.TableName"]
    """<p>The name of the table.</p>"""
    index_name: NotRequired["capo_dynamodb.types.index_name.IndexName"]
    """<p>The name of the global secondary index, if applicable.</p>"""
    contributor_insights_status: NotRequired[
        "capo_dynamodb.types.contributor_insights_status.ContributorInsightsStatus"
    ]
    """<p>The status of contributor insights</p>"""
    contributor_insights_mode: NotRequired[
        "capo_dynamodb.types.contributor_insights_mode.ContributorInsightsMode"
    ]
    """<p>The updated mode of CloudWatch Contributor Insights that determines whether to monitor all access and throttled events or to track throttled events exclusively.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> UpdateContributorInsightsOutput:
    out: UpdateContributorInsightsOutput = {}  # type: ignore[typeddict-item]
    if data.get("TableName") is not None:
        out["table_name"] = data["TableName"]
    if data.get("IndexName") is not None:
        out["index_name"] = data["IndexName"]
    if data.get("ContributorInsightsStatus") is not None:
        import capo_dynamodb.types.contributor_insights_status

        out["contributor_insights_status"] = (
            capo_dynamodb.types.contributor_insights_status._deserialize_aws_json_1_0(
                data["ContributorInsightsStatus"]
            )
        )
    if data.get("ContributorInsightsMode") is not None:
        import capo_dynamodb.types.contributor_insights_mode

        out["contributor_insights_mode"] = (
            capo_dynamodb.types.contributor_insights_mode._deserialize_aws_json_1_0(
                data["ContributorInsightsMode"]
            )
        )
    return out
