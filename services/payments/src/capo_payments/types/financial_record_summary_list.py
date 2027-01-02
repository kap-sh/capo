"""Generated from Smithy shape ``com.amazonaws.payments#FinancialRecordSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_payments.types.financial_record_summary

FinancialRecordSummaryList: TypeAlias = list[
    "capo_payments.types.financial_record_summary.FinancialRecordSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> FinancialRecordSummaryList:
    import capo_payments.types.financial_record_summary

    out: FinancialRecordSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_payments.types.financial_record_summary._deserialize_aws_json_1_0(item)
        )
    return out
