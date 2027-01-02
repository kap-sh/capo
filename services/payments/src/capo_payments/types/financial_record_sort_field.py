"""Generated from Smithy shape ``com.amazonaws.payments#FinancialRecordSortField``."""

from typing import Literal, TypeAlias

FinancialRecordSortField: TypeAlias = Literal["ISSUED_AT",]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: FinancialRecordSortField) -> str:
    return value
