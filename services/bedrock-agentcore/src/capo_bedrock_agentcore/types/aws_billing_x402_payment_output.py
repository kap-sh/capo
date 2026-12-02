"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#AwsBillingX402PaymentOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.aws_billing_payment_token
    import capo_bedrock_agentcore.types.version


class AwsBillingX402PaymentOutput(TypedDict, closed=True):
    version: "capo_bedrock_agentcore.types.version.Version"
    """<p>The x402 protocol version. This is the same value as the <code>version</code> in the request.</p>"""
    payment_token: (
        "capo_bedrock_agentcore.types.aws_billing_payment_token.AwsBillingPaymentToken"
    )
    """<p>The payment token, a signed JSON Web Token (JWT). Include it when you retry your request to the seller. Treat the payment token as a credential: don't log or share it.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: AwsBillingX402PaymentOutput) -> dict:
    out: dict = {}
    out["version"] = value["version"]
    out["paymentToken"] = value["payment_token"]
    return out


def deserialize_json(data: dict) -> AwsBillingX402PaymentOutput:
    out: AwsBillingX402PaymentOutput = {}  # type: ignore[typeddict-item]
    if data.get("version") is not None:
        out["version"] = data["version"]
    else:
        out["version"] = ""
    if data.get("paymentToken") is not None:
        out["payment_token"] = data["paymentToken"]
    else:
        out["payment_token"] = ""
    return out


def redact_sensitive(value: AwsBillingX402PaymentOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "payment_token" in value:
        out["payment_token"] = "*** Sensitive Data Redacted ***"
    return out
