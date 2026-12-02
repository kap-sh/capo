"""Generated from Smithy shape ``com.amazonaws.payments#GetPaymentInstrumentResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_payments.errors import DeserializationError

if TYPE_CHECKING:
    import capo_payments.types.payment_instrument


class GetPaymentInstrumentResponse(TypedDict, closed=True):
    payment_instrument: "capo_payments.types.payment_instrument.PaymentInstrument"
    """<p>The payment instrument, including the details that are specific to its payment method.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: GetPaymentInstrumentResponse) -> dict:
    out: dict = {}
    import capo_payments.types.payment_instrument

    out["paymentInstrument"] = (
        capo_payments.types.payment_instrument.serialize_aws_json_1_0(
            value["payment_instrument"]
        )
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> GetPaymentInstrumentResponse:
    out: GetPaymentInstrumentResponse = {}  # type: ignore[typeddict-item]
    if data.get("paymentInstrument") is not None:
        import capo_payments.types.payment_instrument

        out["payment_instrument"] = (
            capo_payments.types.payment_instrument.deserialize_aws_json_1_0(
                data["paymentInstrument"]
            )
        )
    else:
        raise DeserializationError(
            "GetPaymentInstrumentResponse.payment_instrument required"
        )
    return out


def redact_sensitive(value: GetPaymentInstrumentResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "payment_instrument" in value:
        import capo_payments.types.payment_instrument

        out["payment_instrument"] = (
            capo_payments.types.payment_instrument.redact_sensitive(
                value["payment_instrument"]
            )
        )
    return out
