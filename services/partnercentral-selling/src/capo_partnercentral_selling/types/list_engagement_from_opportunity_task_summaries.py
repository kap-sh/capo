"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#ListEngagementFromOpportunityTaskSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.list_engagement_from_opportunity_task_summary

ListEngagementFromOpportunityTaskSummaries: TypeAlias = list[
    "capo_partnercentral_selling.types.list_engagement_from_opportunity_task_summary.ListEngagementFromOpportunityTaskSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ListEngagementFromOpportunityTaskSummaries:
    import capo_partnercentral_selling.types.list_engagement_from_opportunity_task_summary

    out: ListEngagementFromOpportunityTaskSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_selling.types.list_engagement_from_opportunity_task_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out
