"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#ListEngagementGroupsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.engagement_group_summaries
    import capo_partnercentral_selling.types.leads_next_token


class ListEngagementGroupsResponse(TypedDict, closed=True):
    engagement_group_summaries: NotRequired[
        "capo_partnercentral_selling.types.engagement_group_summaries.EngagementGroupSummaries"
    ]
    """<p>An array of engagement groups that are available to you in the specified catalog. The array is empty when no groups are available.</p>"""
    next_token: NotRequired[
        "capo_partnercentral_selling.types.leads_next_token.LeadsNextToken"
    ]
    """<p>A pagination token used to retrieve the next set of results in subsequent calls. The response includes this token only when additional result pages are available.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListEngagementGroupsResponse:
    out: ListEngagementGroupsResponse = {}  # type: ignore[typeddict-item]
    if data.get("EngagementGroupSummaries") is not None:
        import capo_partnercentral_selling.types.engagement_group_summaries

        out["engagement_group_summaries"] = (
            capo_partnercentral_selling.types.engagement_group_summaries._deserialize_aws_json_1_0(
                data["EngagementGroupSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
