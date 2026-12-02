"""Generated from Smithy shape ``com.amazonaws.payments#GetPaymentInstrumentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_payments.types.payment_instrument_identifier


class GetPaymentInstrumentRequest(TypedDict, closed=True):
    identifier: (
        "capo_payments.types.payment_instrument_identifier.PaymentInstrumentIdentifier"
    )
    """<p>The instrument to retrieve. Specify one of the following:</p> <ul> <li> <p>The Amazon Resource Name (ARN) of the instrument, as <code>ListPaymentInstruments</code> returns in <code>arn</code>. The ARN must be for an instrument on your account.</p> </li> <li> <p>The ID of the instrument, as <code>ListPaymentInstruments</code> returns in <code>id</code>.</p> </li> </ul>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: GetPaymentInstrumentRequest) -> dict:
    out: dict = {}
    out["identifier"] = value["identifier"]
    return out


def deserialize_aws_json_1_0(data: dict) -> GetPaymentInstrumentRequest:
    out: GetPaymentInstrumentRequest = {}  # type: ignore[typeddict-item]
    if data.get("identifier") is not None:
        out["identifier"] = data["identifier"]
    else:
        out["identifier"] = ""
    return out
