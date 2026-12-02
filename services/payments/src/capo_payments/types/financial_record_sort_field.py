"""Generated from Smithy shape ``com.amazonaws.payments#FinancialRecordSortField``."""

from typing import Literal, TypeAlias, cast

FinancialRecordSortField: TypeAlias = Literal["ISSUED_AT",]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: FinancialRecordSortField) -> str:
    return value


def deserialize_aws_json_1_0(data: str) -> FinancialRecordSortField:
    return cast(FinancialRecordSortField, data)
