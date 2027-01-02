"""Generated from Smithy shape ``com.amazonaws.billing#InvestmentMultipliers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_billing.types.investment_multiplier

InvestmentMultipliers: TypeAlias = list[
    "capo_billing.types.investment_multiplier.InvestmentMultiplier"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> InvestmentMultipliers:
    import capo_billing.types.investment_multiplier

    out: InvestmentMultipliers = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_billing.types.investment_multiplier._deserialize_aws_json_1_0(item)
        )
    return out
