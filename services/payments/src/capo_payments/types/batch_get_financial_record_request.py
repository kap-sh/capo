"""Generated from Smithy shape ``com.amazonaws.payments#BatchGetFinancialRecordRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_payments.types.financial_record_key_list


class BatchGetFinancialRecordRequest(TypedDict, closed=True):
    keys: "capo_payments.types.financial_record_key_list.FinancialRecordKeyList"
    """<p>The keys of the financial records to retrieve. Each key is either the record's ID or its invoice ID.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: BatchGetFinancialRecordRequest) -> dict:
    out: dict = {}
    import capo_payments.types.financial_record_key_list

    out["keys"] = capo_payments.types.financial_record_key_list.serialize_aws_json_1_0(
        value["keys"]
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> BatchGetFinancialRecordRequest:
    out: BatchGetFinancialRecordRequest = {}  # type: ignore[typeddict-item]
    if data.get("keys") is not None:
        import capo_payments.types.financial_record_key_list

        out["keys"] = (
            capo_payments.types.financial_record_key_list.deserialize_aws_json_1_0(
                data["keys"]
            )
        )
    else:
        out["keys"] = []
    return out
