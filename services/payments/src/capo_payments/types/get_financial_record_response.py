"""Generated from Smithy shape ``com.amazonaws.payments#GetFinancialRecordResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_payments.errors import DeserializationError

if TYPE_CHECKING:
    import capo_payments.types.financial_record


class GetFinancialRecordResponse(TypedDict, closed=True):
    financial_record: "capo_payments.types.financial_record.FinancialRecord"
    """<p>The requested financial record.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: GetFinancialRecordResponse) -> dict:
    out: dict = {}
    import capo_payments.types.financial_record

    out["financialRecord"] = (
        capo_payments.types.financial_record.serialize_aws_json_1_0(
            value["financial_record"]
        )
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> GetFinancialRecordResponse:
    out: GetFinancialRecordResponse = {}  # type: ignore[typeddict-item]
    if data.get("financialRecord") is not None:
        import capo_payments.types.financial_record

        out["financial_record"] = (
            capo_payments.types.financial_record.deserialize_aws_json_1_0(
                data["financialRecord"]
            )
        )
    else:
        raise DeserializationError(
            "GetFinancialRecordResponse.financial_record required"
        )
    return out
