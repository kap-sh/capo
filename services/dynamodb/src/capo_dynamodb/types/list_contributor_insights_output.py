"""Generated from Smithy shape ``com.amazonaws.dynamodb#ListContributorInsightsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.contributor_insights_summaries
    import capo_dynamodb.types.next_token_string


class ListContributorInsightsOutput(TypedDict, closed=True):
    contributor_insights_summaries: NotRequired[
        "capo_dynamodb.types.contributor_insights_summaries.ContributorInsightsSummaries"
    ]
    """<p>A list of ContributorInsightsSummary.</p>"""
    next_token: NotRequired["capo_dynamodb.types.next_token_string.NextTokenString"]
    """<p>A token to go to the next page if there is one.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListContributorInsightsOutput:
    out: ListContributorInsightsOutput = {}  # type: ignore[typeddict-item]
    if data.get("ContributorInsightsSummaries") is not None:
        import capo_dynamodb.types.contributor_insights_summaries

        out["contributor_insights_summaries"] = (
            capo_dynamodb.types.contributor_insights_summaries._deserialize_aws_json_1_0(
                data["ContributorInsightsSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
