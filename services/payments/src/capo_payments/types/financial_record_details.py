"""Generated from Smithy shape ``com.amazonaws.payments#FinancialRecordDetails``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_payments.errors import DeserializationError, SerializationError
from capo_payments.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_payments.types.credit_memo_details
    import capo_payments.types.invoice_details


class FinancialRecordDetailsInvoiceDetailsMember(TypedDict, closed=True):
    invoiceDetails: "capo_payments.types.invoice_details.InvoiceDetails"


class FinancialRecordDetailsCreditMemoDetailsMember(TypedDict, closed=True):
    creditMemoDetails: "capo_payments.types.credit_memo_details.CreditMemoDetails"


FinancialRecordDetails: TypeAlias = (
    FinancialRecordDetailsInvoiceDetailsMember
    | FinancialRecordDetailsCreditMemoDetailsMember
    | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: FinancialRecordDetails) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"FinancialRecordDetails: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "invoiceDetails" in value:
        import capo_payments.types.invoice_details

        return {
            "invoiceDetails": capo_payments.types.invoice_details.serialize_aws_json_1_0(
                value["invoiceDetails"]
            )
        }
    elif "creditMemoDetails" in value:
        import capo_payments.types.credit_memo_details

        return {
            "creditMemoDetails": capo_payments.types.credit_memo_details.serialize_aws_json_1_0(
                value["creditMemoDetails"]
            )
        }
    else:
        raise SerializationError("FinancialRecordDetails: no variant present")


def deserialize_aws_json_1_0(data: dict) -> FinancialRecordDetails:
    if data.get("invoiceDetails") is not None:
        import capo_payments.types.invoice_details

        return {
            "invoiceDetails": capo_payments.types.invoice_details.deserialize_aws_json_1_0(
                data["invoiceDetails"]
            )
        }
    elif data.get("creditMemoDetails") is not None:
        import capo_payments.types.credit_memo_details

        return {
            "creditMemoDetails": capo_payments.types.credit_memo_details.deserialize_aws_json_1_0(
                data["creditMemoDetails"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("FinancialRecordDetails: no recognized variant key")
