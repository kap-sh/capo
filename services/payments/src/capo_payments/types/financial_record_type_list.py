"""Generated from Smithy shape ``com.amazonaws.payments#FinancialRecordTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_payments.types.financial_record_type

FinancialRecordTypeList: TypeAlias = list[
    "capo_payments.types.financial_record_type.FinancialRecordType"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: FinancialRecordTypeList) -> list:
    import capo_payments.types.financial_record_type

    out: list = []
    for item in value:
        out.append(
            capo_payments.types.financial_record_type._serialize_aws_json_1_0(item)
        )
    return out
