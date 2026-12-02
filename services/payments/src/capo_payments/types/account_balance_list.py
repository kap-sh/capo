"""Generated from Smithy shape ``com.amazonaws.payments#AccountBalanceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_payments.types.account_balance

AccountBalanceList: TypeAlias = list[
    "capo_payments.types.account_balance.AccountBalance"
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: AccountBalanceList) -> list:
    import capo_payments.types.account_balance

    out: list = []
    for item in value:
        out.append(capo_payments.types.account_balance.serialize_aws_json_1_0(item))
    return out


def deserialize_aws_json_1_0(data: list) -> AccountBalanceList:
    import capo_payments.types.account_balance

    out: AccountBalanceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_payments.types.account_balance.deserialize_aws_json_1_0(item))
    return out
