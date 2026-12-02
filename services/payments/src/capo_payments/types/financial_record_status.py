"""Generated from Smithy shape ``com.amazonaws.payments#FinancialRecordStatus``."""

from typing import Literal, TypeAlias, cast

FinancialRecordStatus: TypeAlias = Literal[
    "OUTSTANDING",
    "PROCESSING",
    "SETTLED",
    "CANCELED",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: FinancialRecordStatus) -> str:
    return value


def deserialize_aws_json_1_0(data: str) -> FinancialRecordStatus:
    return cast(FinancialRecordStatus, data)
