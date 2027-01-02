"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#EngagementSummaryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.engagement_summary

EngagementSummaryList: TypeAlias = list[
    "capo_partnercentral_selling.types.engagement_summary.EngagementSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> EngagementSummaryList:
    import capo_partnercentral_selling.types.engagement_summary

    out: EngagementSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_selling.types.engagement_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out


def _redact_sensitive(value: EngagementSummaryList) -> list[Any]:
    import capo_partnercentral_selling.types.engagement_summary

    return [
        capo_partnercentral_selling.types.engagement_summary._redact_sensitive(item)
        for item in value
    ]
