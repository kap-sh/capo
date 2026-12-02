"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#OpportunitySearchExpectedCustomerSpendList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.opportunity_search_expected_customer_spend

OpportunitySearchExpectedCustomerSpendList: TypeAlias = list[
    "capo_partnercentral_selling.types.opportunity_search_expected_customer_spend.OpportunitySearchExpectedCustomerSpend"
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: OpportunitySearchExpectedCustomerSpendList) -> list:
    import capo_partnercentral_selling.types.opportunity_search_expected_customer_spend

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_selling.types.opportunity_search_expected_customer_spend.serialize_aws_json_1_0(
                item
            )
        )
    return out


def deserialize_aws_json_1_0(data: list) -> OpportunitySearchExpectedCustomerSpendList:
    import capo_partnercentral_selling.types.opportunity_search_expected_customer_spend

    out: OpportunitySearchExpectedCustomerSpendList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_selling.types.opportunity_search_expected_customer_spend.deserialize_aws_json_1_0(
                item
            )
        )
    return out


def redact_sensitive(value: OpportunitySearchExpectedCustomerSpendList) -> list[Any]:
    import capo_partnercentral_selling.types.opportunity_search_expected_customer_spend

    return [
        capo_partnercentral_selling.types.opportunity_search_expected_customer_spend.redact_sensitive(
            item
        )
        for item in value
    ]
