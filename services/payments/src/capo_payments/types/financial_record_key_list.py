"""Generated from Smithy shape ``com.amazonaws.payments#FinancialRecordKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_payments.types.financial_record_key

FinancialRecordKeyList: TypeAlias = list[
    "capo_payments.types.financial_record_key.FinancialRecordKey"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: FinancialRecordKeyList) -> list:
    import capo_payments.types.financial_record_key

    out: list = []
    for item in value:
        out.append(
            capo_payments.types.financial_record_key._serialize_aws_json_1_0(item)
        )
    return out
