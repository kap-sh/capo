"""Generated from Smithy shape ``com.amazonaws.payments#FinancialRecordList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_payments.types.financial_record

FinancialRecordList: TypeAlias = list[
    "capo_payments.types.financial_record.FinancialRecord"
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: FinancialRecordList) -> list:
    import capo_payments.types.financial_record

    out: list = []
    for item in value:
        out.append(capo_payments.types.financial_record.serialize_aws_json_1_0(item))
    return out


def deserialize_aws_json_1_0(data: list) -> FinancialRecordList:
    import capo_payments.types.financial_record

    out: FinancialRecordList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_payments.types.financial_record.deserialize_aws_json_1_0(item))
    return out
