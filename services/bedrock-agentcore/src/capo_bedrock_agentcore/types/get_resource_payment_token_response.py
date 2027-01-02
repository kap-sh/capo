"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#GetResourcePaymentTokenResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.payment_token_response_output


class GetResourcePaymentTokenResponse(TypedDict, closed=True):
    payment_token_response: "capo_bedrock_agentcore.types.payment_token_response_output.PaymentTokenResponseOutput"
    """<p>Vendor-specific token response output. Contains all response data in a type-safe, vendor-specific structure.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetResourcePaymentTokenResponse:
    out: GetResourcePaymentTokenResponse = {}  # type: ignore[typeddict-item]
    if data.get("paymentTokenResponse") is not None:
        import capo_bedrock_agentcore.types.payment_token_response_output

        out["payment_token_response"] = (
            capo_bedrock_agentcore.types.payment_token_response_output._deserialize_json(
                data["paymentTokenResponse"]
            )
        )
    else:
        out["payment_token_response"] = {"$unknown": {"name": ""}}
    return out


def _redact_sensitive(value: GetResourcePaymentTokenResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "payment_token_response" in value:
        import capo_bedrock_agentcore.types.payment_token_response_output

        out["payment_token_response"] = (
            capo_bedrock_agentcore.types.payment_token_response_output._redact_sensitive(
                value["payment_token_response"]
            )
        )
    return out
