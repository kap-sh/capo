"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#EngagementSearchSummaryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.engagement_search_summary

EngagementSearchSummaryList: TypeAlias = list[
    "capo_partnercentral_selling.types.engagement_search_summary.EngagementSearchSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> EngagementSearchSummaryList:
    import capo_partnercentral_selling.types.engagement_search_summary

    out: EngagementSearchSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_selling.types.engagement_search_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out


def _redact_sensitive(value: EngagementSearchSummaryList) -> list[Any]:
    import capo_partnercentral_selling.types.engagement_search_summary

    return [
        capo_partnercentral_selling.types.engagement_search_summary._redact_sensitive(
            item
        )
        for item in value
    ]
