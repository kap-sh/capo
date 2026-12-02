"""Generated from Smithy shape ``com.amazonaws.payments#FinancialRecordTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_payments.types.financial_record_type

FinancialRecordTypeList: TypeAlias = list[
    "capo_payments.types.financial_record_type.FinancialRecordType"
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: FinancialRecordTypeList) -> list:
    import capo_payments.types.financial_record_type

    out: list = []
    for item in value:
        out.append(
            capo_payments.types.financial_record_type.serialize_aws_json_1_0(item)
        )
    return out


def deserialize_aws_json_1_0(data: list) -> FinancialRecordTypeList:
    import capo_payments.types.financial_record_type

    out: FinancialRecordTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_payments.types.financial_record_type.deserialize_aws_json_1_0(item)
        )
    return out
