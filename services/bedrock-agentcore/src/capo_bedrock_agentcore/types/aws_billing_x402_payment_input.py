"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#AwsBillingX402PaymentInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.aws_billing_payment_options
    import capo_bedrock_agentcore.types.payment_document
    import capo_bedrock_agentcore.types.version


class AwsBillingX402PaymentInput(TypedDict, closed=True):
    version: "capo_bedrock_agentcore.types.version.Version"
    """<p>The x402 protocol version of the seller's HTTP 402 response, from its <code>x402Version</code> field. For example, <code>2</code>.</p>"""
    payload: "capo_bedrock_agentcore.types.payment_document.PaymentDocument"
    """<p>The seller's x402 payment requirement for Amazon Web Services Billing, passed unchanged as a JSON object. The service reads the seller-signed quote token from <code>extra.quoteToken</code> and returns a <code>ValidationException</code> if it is missing or invalid. Any change to the quote token invalidates its signature.</p>"""
    options: NotRequired[
        "capo_bedrock_agentcore.types.aws_billing_payment_options.AwsBillingPaymentOptions"
    ]
    """<p>Optional settings for the Amazon Web Services Billing payment.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsBillingX402PaymentInput) -> dict:
    out: dict = {}
    out["version"] = value["version"]
    out["payload"] = value["payload"]
    if "options" in value:
        import capo_bedrock_agentcore.types.aws_billing_payment_options

        out["options"] = (
            capo_bedrock_agentcore.types.aws_billing_payment_options._serialize_json(
                value["options"]
            )
        )
    return out


def _redact_sensitive(value: AwsBillingX402PaymentInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "payload" in value:
        out["payload"] = "*** Sensitive Data Redacted ***"
    return out
