"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#EngagementMemberSummaries``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.engagement_member_summary

EngagementMemberSummaries: TypeAlias = list[
    "capo_partnercentral_selling.types.engagement_member_summary.EngagementMemberSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> EngagementMemberSummaries:
    import capo_partnercentral_selling.types.engagement_member_summary

    out: EngagementMemberSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_selling.types.engagement_member_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out


def _redact_sensitive(value: EngagementMemberSummaries) -> list[Any]:
    import capo_partnercentral_selling.types.engagement_member_summary

    return [
        capo_partnercentral_selling.types.engagement_member_summary._redact_sensitive(
            item
        )
        for item in value
    ]
