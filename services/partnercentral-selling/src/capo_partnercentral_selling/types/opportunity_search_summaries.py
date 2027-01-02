"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#OpportunitySearchSummaries``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.opportunity_search_summary

OpportunitySearchSummaries: TypeAlias = list[
    "capo_partnercentral_selling.types.opportunity_search_summary.OpportunitySearchSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> OpportunitySearchSummaries:
    import capo_partnercentral_selling.types.opportunity_search_summary

    out: OpportunitySearchSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_selling.types.opportunity_search_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out


def _redact_sensitive(value: OpportunitySearchSummaries) -> list[Any]:
    import capo_partnercentral_selling.types.opportunity_search_summary

    return [
        capo_partnercentral_selling.types.opportunity_search_summary._redact_sensitive(
            item
        )
        for item in value
    ]
