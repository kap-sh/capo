"""Generated from Smithy shape ``com.amazonaws.payments#FinancialRecordKey``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_payments.errors import DeserializationError, SerializationError
from capo_payments.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_payments.types.financial_record_identifier
    import capo_payments.types.invoice_id


class FinancialRecordKeyIdentifierMember(TypedDict, closed=True):
    identifier: (
        "capo_payments.types.financial_record_identifier.FinancialRecordIdentifier"
    )


class FinancialRecordKeyInvoiceIdentifierMember(TypedDict, closed=True):
    invoiceIdentifier: "capo_payments.types.invoice_id.InvoiceId"


FinancialRecordKey: TypeAlias = (
    FinancialRecordKeyIdentifierMember
    | FinancialRecordKeyInvoiceIdentifierMember
    | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: FinancialRecordKey) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"FinancialRecordKey: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "identifier" in value:
        return {"identifier": value["identifier"]}
    elif "invoiceIdentifier" in value:
        return {"invoiceIdentifier": value["invoiceIdentifier"]}
    else:
        raise SerializationError("FinancialRecordKey: no variant present")


def _deserialize_aws_json_1_0(data: dict) -> FinancialRecordKey:
    if data.get("identifier") is not None:
        return {"identifier": data["identifier"]}
    elif data.get("invoiceIdentifier") is not None:
        return {"invoiceIdentifier": data["invoiceIdentifier"]}
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("FinancialRecordKey: no recognized variant key")
