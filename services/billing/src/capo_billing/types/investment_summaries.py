"""Generated from Smithy shape ``com.amazonaws.billing#InvestmentSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_billing.types.investment_summary

InvestmentSummaries: TypeAlias = list[
    "capo_billing.types.investment_summary.InvestmentSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> InvestmentSummaries:
    import capo_billing.types.investment_summary

    out: InvestmentSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_billing.types.investment_summary._deserialize_aws_json_1_0(item)
        )
    return out
