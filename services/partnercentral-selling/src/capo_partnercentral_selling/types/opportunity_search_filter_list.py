"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#OpportunitySearchFilterList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.opportunity_search_filter

OpportunitySearchFilterList: TypeAlias = list[
    "capo_partnercentral_selling.types.opportunity_search_filter.OpportunitySearchFilter"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: OpportunitySearchFilterList) -> list:
    import capo_partnercentral_selling.types.opportunity_search_filter

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_selling.types.opportunity_search_filter._serialize_aws_json_1_0(
                item
            )
        )
    return out


def _redact_sensitive(value: OpportunitySearchFilterList) -> list[Any]:
    import capo_partnercentral_selling.types.opportunity_search_filter

    return [
        capo_partnercentral_selling.types.opportunity_search_filter._redact_sensitive(
            item
        )
        for item in value
    ]
