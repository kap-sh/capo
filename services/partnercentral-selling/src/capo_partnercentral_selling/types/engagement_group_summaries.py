"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#EngagementGroupSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.engagement_group_summary

EngagementGroupSummaries: TypeAlias = list[
    "capo_partnercentral_selling.types.engagement_group_summary.EngagementGroupSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> EngagementGroupSummaries:
    import capo_partnercentral_selling.types.engagement_group_summary

    out: EngagementGroupSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_selling.types.engagement_group_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out
