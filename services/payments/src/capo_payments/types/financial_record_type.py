"""Generated from Smithy shape ``com.amazonaws.payments#FinancialRecordType``."""

from typing import Literal, TypeAlias, cast

FinancialRecordType: TypeAlias = Literal[
    "INVOICE",
    "CREDIT_MEMO",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: FinancialRecordType) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> FinancialRecordType:
    return cast(FinancialRecordType, data)
