"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#CustomerAccountSummaryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.customer_account_summary

CustomerAccountSummaryList: TypeAlias = list[
    "capo_partnercentral_selling.types.customer_account_summary.CustomerAccountSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> CustomerAccountSummaryList:
    import capo_partnercentral_selling.types.customer_account_summary

    out: CustomerAccountSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_selling.types.customer_account_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out


def _redact_sensitive(value: CustomerAccountSummaryList) -> list[Any]:
    import capo_partnercentral_selling.types.customer_account_summary

    return [
        capo_partnercentral_selling.types.customer_account_summary._redact_sensitive(
            item
        )
        for item in value
    ]
