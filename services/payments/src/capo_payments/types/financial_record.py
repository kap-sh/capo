"""Generated from Smithy shape ``com.amazonaws.payments#FinancialRecord``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_payments.errors import DeserializationError

if TYPE_CHECKING:
    import datetime

    import capo_payments.types.balances
    import capo_payments.types.business_unit
    import capo_payments.types.currency_amount
    import capo_payments.types.financial_record_details
    import capo_payments.types.financial_record_id
    import capo_payments.types.financial_record_status
    import capo_payments.types.financial_record_type
    import capo_payments.types.settlement_status


class FinancialRecord(TypedDict, closed=True):
    id: "capo_payments.types.financial_record_id.FinancialRecordId"
    """<p>The ID that Amazon Web Services Payments issued for the record, such as <code>INV-5364-6253-7364-1342</code>. To retrieve the record again, pass this value to <code>GetFinancialRecord</code> or <code>BatchGetFinancialRecord</code> as <code>identifier</code>.</p>"""
    type: "capo_payments.types.financial_record_type.FinancialRecordType"
    """<p>The type of the financial record. The populated member of <code>details</code> matches this type. The following values are valid:</p> <ul> <li> <p> <code>INVOICE</code> – An invoice: a bill from Amazon Web Services. Payments and credit memos applied to the invoice settle it.</p> </li> <li> <p> <code>CREDIT_MEMO</code> – A credit memo: a credit issued to your account, for example for a billing correction or a service credit. Applying it to one or more invoices settles it.</p> </li> </ul>"""
    business_unit: "capo_payments.types.business_unit.BusinessUnit"
    """<p>The Amazon Web Services business unit that issued the record: its merchant of record and its line of business.</p>"""
    amount: "capo_payments.types.currency_amount.CurrencyAmount"
    """<p>The total amount of the financial record, in the currency that the record was issued in. The amount doesn't change as the record is settled. <code>balances</code> shows how much of it is in each settlement state.</p>"""
    balances: "capo_payments.types.balances.Balances"
    """<p>How much of <code>amount</code> is outstanding, processing, settled, and canceled.</p>"""
    settlement_status: "capo_payments.types.settlement_status.SettlementStatus"
    """<p>Whether the record is open or closed. If you receive a <code>status</code> value that you don't recognize, use this member to tell open records from closed ones. The following values are valid:</p> <ul> <li> <p> <code>OPEN</code> – Part of the amount is outstanding or processing. The <code>status</code> is <code>OUTSTANDING</code> or <code>PROCESSING</code>.</p> </li> <li> <p> <code>CLOSED</code> – The whole amount is settled or canceled. The <code>status</code> is <code>SETTLED</code> or <code>CANCELED</code>.</p> </li> </ul> <p>A <code>CLOSED</code> record becomes <code>OPEN</code> again if a payment or credit applied to it is reversed. Its <code>closedAt</code> is then absent until the record closes again.</p>"""
    status: "capo_payments.types.financial_record_status.FinancialRecordStatus"
    """<p>The settlement stage of the record. The following values are valid:</p> <ul> <li> <p> <code>OUTSTANDING</code> – Part of the amount isn't settled, and no settlement is in progress on the record. For an invoice, <code>dueStatus</code> shows whether it's due or past due. The <code>settlementStatus</code> is <code>OPEN</code>.</p> </li> <li> <p> <code>PROCESSING</code> – A settlement of part or all of the amount is in progress, for example a payment that's submitted but not yet confirmed. <code>PROCESSING</code> takes precedence over <code>OUTSTANDING</code>: while any part of the amount is processing, the status is <code>PROCESSING</code>, even if another part is still outstanding. The <code>settlementStatus</code> is <code>OPEN</code>.</p> </li> <li> <p> <code>SETTLED</code> – The whole amount is settled. The <code>settlementStatus</code> is <code>CLOSED</code>.</p> </li> <li> <p> <code>CANCELED</code> – The record is canceled. The part of the amount that wasn't settled isn't collected or applied. The <code>settlementStatus</code> is <code>CLOSED</code>.</p> </li> </ul>"""
    issued_at: "datetime.datetime"
    """<p>The date and time, in UTC, when this record was issued.</p>"""
    closed_at: NotRequired["datetime.datetime"]
    """<p>The date and time, in UTC, when the record was last closed, that is, when its <code>status</code> last became <code>SETTLED</code> or <code>CANCELED</code>. This member is absent while the <code>settlementStatus</code> is <code>OPEN</code>, including after a closed record reopens.</p>"""
    details: "capo_payments.types.financial_record_details.FinancialRecordDetails"
    """<p>The attributes that exist only for the record's type. The populated member matches <code>type</code>: <code>invoiceDetails</code> for an <code>INVOICE</code>, <code>creditMemoDetails</code> for a <code>CREDIT_MEMO</code>.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: FinancialRecord) -> dict:
    out: dict = {}
    out["id"] = value["id"]
    import capo_payments.types.financial_record_type

    out["type"] = capo_payments.types.financial_record_type.serialize_aws_json_1_0(
        value["type"]
    )
    import capo_payments.types.business_unit

    out["businessUnit"] = capo_payments.types.business_unit.serialize_aws_json_1_0(
        value["business_unit"]
    )
    import capo_payments.types.currency_amount

    out["amount"] = capo_payments.types.currency_amount.serialize_aws_json_1_0(
        value["amount"]
    )
    import capo_payments.types.balances

    out["balances"] = capo_payments.types.balances.serialize_aws_json_1_0(
        value["balances"]
    )
    import capo_payments.types.settlement_status

    out["settlementStatus"] = (
        capo_payments.types.settlement_status.serialize_aws_json_1_0(
            value["settlement_status"]
        )
    )
    import capo_payments.types.financial_record_status

    out["status"] = capo_payments.types.financial_record_status.serialize_aws_json_1_0(
        value["status"]
    )
    import capo_payments.types._prelude.timestamp

    out["issuedAt"] = capo_payments.types._prelude.timestamp.serialize_aws_json_1_0(
        value["issued_at"]
    )
    if "closed_at" in value:
        import capo_payments.types._prelude.timestamp

        out["closedAt"] = capo_payments.types._prelude.timestamp.serialize_aws_json_1_0(
            value["closed_at"]
        )
    import capo_payments.types.financial_record_details

    out["details"] = (
        capo_payments.types.financial_record_details.serialize_aws_json_1_0(
            value["details"]
        )
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> FinancialRecord:
    out: FinancialRecord = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("type") is not None:
        import capo_payments.types.financial_record_type

        out["type"] = (
            capo_payments.types.financial_record_type.deserialize_aws_json_1_0(
                data["type"]
            )
        )
    else:
        import typing

        out["type"] = typing.cast(
            "capo_payments.types.financial_record_type.FinancialRecordType", ""
        )
    if data.get("businessUnit") is not None:
        import capo_payments.types.business_unit

        out["business_unit"] = (
            capo_payments.types.business_unit.deserialize_aws_json_1_0(
                data["businessUnit"]
            )
        )
    else:
        raise DeserializationError("FinancialRecord.business_unit required")
    if data.get("amount") is not None:
        import capo_payments.types.currency_amount

        out["amount"] = capo_payments.types.currency_amount.deserialize_aws_json_1_0(
            data["amount"]
        )
    else:
        raise DeserializationError("FinancialRecord.amount required")
    if data.get("balances") is not None:
        import capo_payments.types.balances

        out["balances"] = capo_payments.types.balances.deserialize_aws_json_1_0(
            data["balances"]
        )
    else:
        raise DeserializationError("FinancialRecord.balances required")
    if data.get("settlementStatus") is not None:
        import capo_payments.types.settlement_status

        out["settlement_status"] = (
            capo_payments.types.settlement_status.deserialize_aws_json_1_0(
                data["settlementStatus"]
            )
        )
    else:
        import typing

        out["settlement_status"] = typing.cast(
            "capo_payments.types.settlement_status.SettlementStatus", ""
        )
    if data.get("status") is not None:
        import capo_payments.types.financial_record_status

        out["status"] = (
            capo_payments.types.financial_record_status.deserialize_aws_json_1_0(
                data["status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_payments.types.financial_record_status.FinancialRecordStatus", ""
        )
    if data.get("issuedAt") is not None:
        import capo_payments.types._prelude.timestamp

        out["issued_at"] = (
            capo_payments.types._prelude.timestamp.deserialize_aws_json_1_0(
                data["issuedAt"]
            )
        )
    else:
        import datetime

        out["issued_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("closedAt") is not None:
        import capo_payments.types._prelude.timestamp

        out["closed_at"] = (
            capo_payments.types._prelude.timestamp.deserialize_aws_json_1_0(
                data["closedAt"]
            )
        )
    if data.get("details") is not None:
        import capo_payments.types.financial_record_details

        out["details"] = (
            capo_payments.types.financial_record_details.deserialize_aws_json_1_0(
                data["details"]
            )
        )
    else:
        out["details"] = {"$unknown": {"name": ""}}
    return out
