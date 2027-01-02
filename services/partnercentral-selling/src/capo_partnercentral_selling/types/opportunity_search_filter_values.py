"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#OpportunitySearchFilterValues``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.search_filter_value

OpportunitySearchFilterValues: TypeAlias = list[
    "capo_partnercentral_selling.types.search_filter_value.SearchFilterValue"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: OpportunitySearchFilterValues) -> list:
    return list(value)


def _redact_sensitive(value: OpportunitySearchFilterValues) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
