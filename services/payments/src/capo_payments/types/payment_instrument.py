"""Generated from Smithy shape ``com.amazonaws.payments#PaymentInstrument``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_payments.types.payment_instrument_arn
    import capo_payments.types.payment_instrument_details
    import capo_payments.types.payment_instrument_status
    import capo_payments.types.payment_method


class PaymentInstrument(TypedDict, closed=True):
    arn: "capo_payments.types.payment_instrument_arn.PaymentInstrumentArn"
    """<p>The Amazon Resource Name (ARN) of the instrument. To allow or deny <code>GetPaymentInstrument</code> for this instrument, use the ARN in the <code>Resource</code> element of an Amazon Web Services Identity and Access Management (IAM) policy.</p>"""
    payment_method: "capo_payments.types.payment_method.PaymentMethod"
    """<p>The payment method of the instrument. The following values are valid:</p> <ul> <li> <p> <code>CARD</code> – A credit or debit card.</p> </li> <li> <p> <code>US_ACH_BANK_ACCOUNT</code> – A US bank account debited over Automated Clearing House (ACH).</p> </li> <li> <p> <code>SEPA_BANK_ACCOUNT</code> – A bank account debited over Single Euro Payments Area (SEPA) Direct Debit.</p> </li> <li> <p> <code>UK_BACS_BANK_ACCOUNT</code> – A UK bank account debited over Bacs Direct Debit.</p> </li> <li> <p> <code>IN_NET_BANKING</code> – India net banking. You authorize each payment on your bank's website.</p> </li> <li> <p> <code>CN_BANK_REDIRECT</code> – China bank redirect. You authorize each payment on your bank's website.</p> </li> <li> <p> <code>UPI</code> – Unified Payments Interface, the India real-time payment system.</p> </li> <li> <p> <code>PIX</code> – Pix, the Brazilian Central Bank instant payment system.</p> </li> <li> <p> <code>PAY_BY_INVOICE</code> – Pay by invoice. You pay each invoice yourself, for example by bank transfer, instead of Amazon Web Services collecting payment from a card or a bank account.</p> </li> </ul>"""
    status: "capo_payments.types.payment_instrument_status.PaymentInstrumentStatus"
    """<p>The current status of the instrument. The following values are valid:</p> <ul> <li> <p> <code>ACTIVE</code> – The instrument is set up, and Amazon Web Services can use it for payments. <code>ACTIVE</code> doesn't confirm that the instrument is verified or that a payment with it will succeed. You don't need to take action.</p> </li> <li> <p> <code>INVALID</code> – Amazon Web Services can't use the instrument for payments, for example because its Direct Debit or UPI mandate is no longer valid. This status is permanent. The instrument doesn't return to <code>ACTIVE</code>. To pay with this payment method again, add a new payment instrument.</p> </li> <li> <p> <code>PENDING_SETUP</code> – The instrument needs an action from you before Amazon Web Services can use it, such as resuming a paused UPI mandate in your UPI app. Amazon Web Services doesn't use the instrument for payments until you complete that action.</p> </li> <li> <p> <code>SETUP_IN_PROGRESS</code> – You completed the setup steps, and setup of the instrument is in progress, for example while a Direct Debit or UPI mandate waits for confirmation. Amazon Web Services doesn't use the instrument for payments until setup is complete. You don't need to take action.</p> </li> </ul>"""
    details: NotRequired[
        "capo_payments.types.payment_instrument_details.PaymentInstrumentDetails"
    ]
    """<p>The details that are specific to the instrument's payment method. This member is absent for a payment method that has no additional details.</p>"""
    created_at: NotRequired["datetime.datetime"]
    """<p>The date and time, in UTC, when the instrument was registered.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The date and time, in UTC, when the instrument was last changed.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: PaymentInstrument) -> dict:
    out: dict = {}
    out["arn"] = value["arn"]
    import capo_payments.types.payment_method

    out["paymentMethod"] = capo_payments.types.payment_method.serialize_aws_json_1_0(
        value["payment_method"]
    )
    import capo_payments.types.payment_instrument_status

    out["status"] = (
        capo_payments.types.payment_instrument_status.serialize_aws_json_1_0(
            value["status"]
        )
    )
    if "details" in value:
        import capo_payments.types.payment_instrument_details

        out["details"] = (
            capo_payments.types.payment_instrument_details.serialize_aws_json_1_0(
                value["details"]
            )
        )
    if "created_at" in value:
        import capo_payments.types._prelude.timestamp

        out["createdAt"] = (
            capo_payments.types._prelude.timestamp.serialize_aws_json_1_0(
                value["created_at"]
            )
        )
    if "updated_at" in value:
        import capo_payments.types._prelude.timestamp

        out["updatedAt"] = (
            capo_payments.types._prelude.timestamp.serialize_aws_json_1_0(
                value["updated_at"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> PaymentInstrument:
    out: PaymentInstrument = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    if data.get("paymentMethod") is not None:
        import capo_payments.types.payment_method

        out["payment_method"] = (
            capo_payments.types.payment_method.deserialize_aws_json_1_0(
                data["paymentMethod"]
            )
        )
    else:
        import typing

        out["payment_method"] = typing.cast(
            "capo_payments.types.payment_method.PaymentMethod", ""
        )
    if data.get("status") is not None:
        import capo_payments.types.payment_instrument_status

        out["status"] = (
            capo_payments.types.payment_instrument_status.deserialize_aws_json_1_0(
                data["status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_payments.types.payment_instrument_status.PaymentInstrumentStatus", ""
        )
    if data.get("details") is not None:
        import capo_payments.types.payment_instrument_details

        out["details"] = (
            capo_payments.types.payment_instrument_details.deserialize_aws_json_1_0(
                data["details"]
            )
        )
    if data.get("createdAt") is not None:
        import capo_payments.types._prelude.timestamp

        out["created_at"] = (
            capo_payments.types._prelude.timestamp.deserialize_aws_json_1_0(
                data["createdAt"]
            )
        )
    if data.get("updatedAt") is not None:
        import capo_payments.types._prelude.timestamp

        out["updated_at"] = (
            capo_payments.types._prelude.timestamp.deserialize_aws_json_1_0(
                data["updatedAt"]
            )
        )
    return out


def redact_sensitive(value: PaymentInstrument) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "details" in value:
        import capo_payments.types.payment_instrument_details

        out["details"] = (
            capo_payments.types.payment_instrument_details.redact_sensitive(
                value["details"]
            )
        )
    return out
