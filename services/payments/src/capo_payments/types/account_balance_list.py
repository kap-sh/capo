"""Generated from Smithy shape ``com.amazonaws.payments#AccountBalanceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_payments.types.account_balance

AccountBalanceList: TypeAlias = list[
    "capo_payments.types.account_balance.AccountBalance"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> AccountBalanceList:
    import capo_payments.types.account_balance

    out: AccountBalanceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_payments.types.account_balance._deserialize_aws_json_1_0(item))
    return out
