"""Generated from Smithy shape ``com.amazonaws.payments#BatchGetFinancialRecordResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_payments.types.financial_record_error_list
    import capo_payments.types.financial_record_list


class BatchGetFinancialRecordResponse(TypedDict, closed=True):
    financial_records: "capo_payments.types.financial_record_list.FinancialRecordList"
    """<p>The financial records that the operation retrieved, in no particular order. This list contains fewer records than you requested when <code>errors</code> names one or more keys.</p>"""
    errors: "capo_payments.types.financial_record_error_list.FinancialRecordErrorList"
    """<p>The errors for the records that the operation couldn't retrieve, one for each record, with the key as you requested it and the reason. This list is empty when the operation retrieved every record.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: BatchGetFinancialRecordResponse) -> dict:
    out: dict = {}
    import capo_payments.types.financial_record_list

    out["financialRecords"] = (
        capo_payments.types.financial_record_list.serialize_aws_json_1_0(
            value["financial_records"]
        )
    )
    import capo_payments.types.financial_record_error_list

    out["errors"] = (
        capo_payments.types.financial_record_error_list.serialize_aws_json_1_0(
            value["errors"]
        )
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> BatchGetFinancialRecordResponse:
    out: BatchGetFinancialRecordResponse = {}  # type: ignore[typeddict-item]
    if data.get("financialRecords") is not None:
        import capo_payments.types.financial_record_list

        out["financial_records"] = (
            capo_payments.types.financial_record_list.deserialize_aws_json_1_0(
                data["financialRecords"]
            )
        )
    else:
        out["financial_records"] = []
    if data.get("errors") is not None:
        import capo_payments.types.financial_record_error_list

        out["errors"] = (
            capo_payments.types.financial_record_error_list.deserialize_aws_json_1_0(
                data["errors"]
            )
        )
    else:
        out["errors"] = []
    return out
