"""Generated from Smithy shape ``com.amazonaws.payments#FinancialRecordErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_payments.types.financial_record_error

FinancialRecordErrorList: TypeAlias = list[
    "capo_payments.types.financial_record_error.FinancialRecordError"
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: FinancialRecordErrorList) -> list:
    import capo_payments.types.financial_record_error

    out: list = []
    for item in value:
        out.append(
            capo_payments.types.financial_record_error.serialize_aws_json_1_0(item)
        )
    return out


def deserialize_aws_json_1_0(data: list) -> FinancialRecordErrorList:
    import capo_payments.types.financial_record_error

    out: FinancialRecordErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_payments.types.financial_record_error.deserialize_aws_json_1_0(item)
        )
    return out
