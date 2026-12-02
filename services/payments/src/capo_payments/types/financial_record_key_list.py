"""Generated from Smithy shape ``com.amazonaws.payments#FinancialRecordKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_payments.types.financial_record_key

FinancialRecordKeyList: TypeAlias = list[
    "capo_payments.types.financial_record_key.FinancialRecordKey"
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: FinancialRecordKeyList) -> list:
    import capo_payments.types.financial_record_key

    out: list = []
    for item in value:
        out.append(
            capo_payments.types.financial_record_key.serialize_aws_json_1_0(item)
        )
    return out


def deserialize_aws_json_1_0(data: list) -> FinancialRecordKeyList:
    import capo_payments.types.financial_record_key

    out: FinancialRecordKeyList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_payments.types.financial_record_key.deserialize_aws_json_1_0(item)
        )
    return out
