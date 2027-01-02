"""Generated from Smithy shape ``com.amazonaws.payments#BalanceType``."""

from typing import Literal, TypeAlias

BalanceType: TypeAlias = Literal[
    "INVOICES_DUE",
    "INVOICES_PAST_DUE",
    "OUTSTANDING_CREDIT_MEMOS",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: BalanceType) -> str:
    return value
